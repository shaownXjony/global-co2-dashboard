# app/app.py

from pathlib import Path
import traceback
import logging

import pandas as pd
import numpy as np

from dash import Dash, html, dcc, Input, Output, State
import plotly.express as px
import plotly.graph_objects as go
from flask_caching import Cache

# ---------- Setup logging ----------
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# ---------- Paths & data ----------
ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data" / "cleaned_global_co2.csv"
CACHE_FOLDER = ROOT / "cache"
ASSETS_FOLDER = ROOT / "assets"

CACHE_FOLDER.mkdir(parents=True, exist_ok=True)
ASSETS_FOLDER.mkdir(parents=True, exist_ok=True)

if not DATA_PATH.exists():
    raise FileNotFoundError(f"Cleaned data not found at {DATA_PATH}")

# ---------- Load and validate data ----------
logger.info(f"Loading data from {DATA_PATH}")
df = pd.read_csv(DATA_PATH)

required = {"country", "year", "co2", "co2_per_capita"}
missing_required = required - set(df.columns)
if missing_required:
    raise KeyError(f"Missing required columns: {missing_required}")

# Data preprocessing
df["year"] = pd.to_numeric(df["year"], errors="coerce").astype("Int64")
df = df.dropna(subset=["year", "country"])

# Handle numeric columns safely
numeric_cols = ["co2", "co2_per_capita", "gdp", "population"]
for col in numeric_cols:
    if col in df.columns:
        df[col] = pd.to_numeric(df[col], errors="coerce")
        df[col] = df[col].fillna(0)

YEARS = sorted([int(y) for y in df["year"].dropna().unique()])
if not YEARS:
    raise ValueError("No year values found in dataset.")

DEFAULT_YEAR = YEARS[-1]
MIN_YEAR = min(YEARS)
MAX_YEAR = max(YEARS)

CONTINENTS = sorted(df["continent"].dropna().unique()) if "continent" in df.columns else []
COUNTRIES = sorted(df["country"].dropna().unique())

logger.info(f"Data loaded: {len(df)} rows, {len(COUNTRIES)} countries, years {MIN_YEAR}-{MAX_YEAR}")

# ---------- Plotly defaults ----------
px.defaults.template = "plotly_white"
px.defaults.color_continuous_scale = px.colors.sequential.OrRd

# Continent colors for consistency
CONTINENT_COLORS = {
    'Africa': '#e74c3c',
    'Asia': '#3498db',
    'Europe': '#2ecc71',
    'North America': '#f39c12',
    'South America': '#9b59b6',
    'Oceania': '#1abc9c'
}

# ---------- App setup ----------
app = Dash(
    __name__, 
    title="Global CO₂ Emissions Dashboard",
    suppress_callback_exceptions=True,
    assets_folder=str(ASSETS_FOLDER)
)
server = app.server

cache = Cache(server, config={
    "CACHE_TYPE": "filesystem",
    "CACHE_DIR": str(CACHE_FOLDER),
    "CACHE_DEFAULT_TIMEOUT": 3600,
})

# ---------- Helper functions ----------
def filter_df(year=None, continent=None, countries=None):
    """Filter dataframe based on criteria."""
    try:
        d = df.copy()
        
        if year is not None:
            year = int(year)
            d = d[d["year"] == year]
            
        if continent and continent in CONTINENTS:
            if "continent" in d.columns:
                d = d[d["continent"] == continent]
                
        if countries and isinstance(countries, list) and len(countries) > 0:
            d = d[d["country"].isin(countries)]
            
        return d
    except Exception as e:
        logger.error(f"Error in filter_df: {e}")
        return pd.DataFrame()

def make_empty_figure(message="No data available.", height=400):
    """Create empty figure with message."""
    fig = go.Figure()
    fig.add_annotation(
        text=message,
        xref="paper",
        yref="paper",
        x=0.5,
        y=0.5,
        showarrow=False,
        font=dict(size=14, color="#6b7280")
    )
    fig.update_layout(
        margin=dict(l=10, r=10, t=30, b=10),
        template="plotly_white",
        height=height,
        xaxis=dict(showgrid=False, showticklabels=False, zeroline=False),
        yaxis=dict(showgrid=False, showticklabels=False, zeroline=False)
    )
    return fig

def format_number(num, decimals=0):
    """Format numbers with thousand separators."""
    try:
        if pd.isna(num):
            return "n/a"
        if decimals == 0:
            return f"{int(num):,}"
        return f"{num:,.{decimals}f}"
    except:
        return "n/a"

# ---------- Layout ----------
sidebar = html.Div([
    html.Div([
        html.H3("Global CO₂ Dashboard", className="sidebar-title"),
        html.P("Interactive exploration of historical CO₂ emissions.", className="sidebar-subtitle"),
    ]),
    
    html.Hr(className="sidebar-divider"),

    html.Label("Year", className="label"),
    dcc.Slider(
        id="year-slider",
        min=MIN_YEAR,
        max=MAX_YEAR,
        value=DEFAULT_YEAR,
        marks={int(y): {'label': str(y), 'style': {'fontSize': '10px'}} for y in range(MIN_YEAR, MAX_YEAR + 1, 20)},
        step=1,
        tooltip={"placement": "bottom", "always_visible": True},
        className="year-slider"
    ),
    html.Div(id="selected-year", className="selected-year"),

    html.Label("Continent", className="label"),
    dcc.Dropdown(
        id="continent-dropdown",
        options=[{"label": c, "value": c} for c in CONTINENTS],
        placeholder="All continents",
        value=None,
        clearable=True,
        className="dropdown",
        style={'width': '100%'}
    ),

    html.Label("Country (multi-select)", className="label"),
    dcc.Dropdown(
        id="country-dropdown",
        options=[{"label": c, "value": c} for c in COUNTRIES],
        multi=True,
        placeholder="Select countries to compare",
        value=[],
        className="dropdown",
        style={'width': '100%'}
    ),

    html.Label("Metric", className="label"),
    dcc.Dropdown(
        id="metric-dropdown",
        options=[
            {"label": "CO₂ Emissions (total)", "value": "co2"},
            {"label": "CO₂ per Capita", "value": "co2_per_capita"},
        ],
        value="co2",
        clearable=False,
        className="dropdown",
        style={'width': '100%'}
    ),

    html.Div([
        html.Label("Top N Countries", className="label"),
        dcc.Input(
            id="topn-input",
            type="number",
            min=3,
            max=50,
            value=10,
            step=1,
            className="number-input"
        ),
    ]),
    
    html.Button("Reset Filters", id="reset-btn", n_clicks=0, className="btn btn-primary"),
    
    html.Hr(className="sidebar-divider"),

    html.Div([
        html.Small("Source: Our World in Data", className="source-item"),
        html.Small("License: CC BY 4.0", className="source-item"),
        html.Small(f"Data: {MIN_YEAR}-{MAX_YEAR}", className="source-item source-years")
    ], className="source-info"),
    
    html.Button("Download CSV", id="download-csv", n_clicks=0, className="btn btn-secondary"),
    dcc.Download(id="download-dataframe-csv"),
    
    html.Hr(className="sidebar-divider", style={'marginTop': '16px'}),
    
    html.Div([
        html.Div("Created by", style={'fontSize': '10px', 'color': '#9ca3af', 'marginBottom': '4px'}),
        html.Div("Md. Shaown Rahman", className="creator-name")
    ], className="creator-info"),
], className="sidebar")

# KPI row
kpi_row = html.Div([
    html.Div([
        html.Div("Total CO₂ Emissions", className="kpi-label"),
        html.Div(id="kpi-total-co2", className="kpi-value")
    ], className="kpi-card"),
    html.Div([
        html.Div("Avg CO₂ per Capita", className="kpi-label"),
        html.Div(id="kpi-percap", className="kpi-value")
    ], className="kpi-card"),
    html.Div([
        html.Div("Countries", className="kpi-label"),
        html.Div(id="kpi-countries", className="kpi-value")
    ], className="kpi-card"),
    html.Div([
        html.Div("Year", className="kpi-label"),
        html.Div(id="kpi-year", className="kpi-value")
    ], className="kpi-card"),
], className="kpi-row")

# Main content
main = html.Div([
    kpi_row,
    
    html.Div([
        html.Div(
            dcc.Graph(id="choropleth-fig", config={"displayModeBar": True, "displaylogo": False}),
            className="chart-container map-container"
        ),
        html.Div([
            dcc.Graph(id="topn-bar", config={"displayModeBar": True, "displaylogo": False, "modeBarButtonsToRemove": ['pan2d', 'lasso2d', 'select2d']})
        ], className="chart-container topn-container")
    ], className="charts-row"),
    
    html.Div([
        html.Div([
            dcc.Graph(id="timeseries-fig", config={"displayModeBar": True, "displaylogo": False})
        ], className="chart-container chart-flex"),
        html.Div([
            dcc.Graph(id="scatter-fig", config={"displayModeBar": True, "displaylogo": False})
        ], className="chart-container chart-flex"),
    ], className="charts-row-bottom"),
], className="main-content")

app.layout = html.Div([
    sidebar,
    main
], className="app-container")

# ---------- Callbacks ----------

@app.callback(
    Output("selected-year", "children"),
    Input("year-slider", "value")
)
def show_year(y):
    return f"Selected: {y}"

@app.callback(
    Output("country-dropdown", "options"),
    Output("country-dropdown", "value"),
    Input("continent-dropdown", "value")
)
def update_country_options(selected_continent):
    """Update country dropdown based on continent."""
    try:
        if selected_continent and selected_continent in CONTINENTS:
            if "continent" in df.columns:
                opts = sorted(df.loc[df["continent"] == selected_continent, "country"].dropna().unique())
            else:
                opts = COUNTRIES
        else:
            opts = COUNTRIES
        
        options = [{"label": c, "value": c} for c in opts]
        return options, []
    except Exception as e:
        logger.error(f"Error updating country options: {e}")
        return [{"label": c, "value": c} for c in COUNTRIES], []

@app.callback(
    Output("kpi-total-co2", "children"),
    Output("kpi-percap", "children"),
    Output("kpi-countries", "children"),
    Output("kpi-year", "children"),
    Input("year-slider", "value"),
    Input("continent-dropdown", "value"),
    Input("country-dropdown", "value"),
    Input("metric-dropdown", "value")
)
def update_kpis(year, continent, countries, metric):
    """Update KPI cards."""
    try:
        d = filter_df(year, continent, countries)
        
        if d.empty:
            return "0 Mt", "n/a", "0", str(year)
        
        total = d["co2"].sum()
        avg = d["co2_per_capita"].replace(0, np.nan).mean()
        n = d["country"].nunique()
        
        total_str = f"{format_number(total)} Mt"
        avg_str = f"{format_number(avg, 2)} t" if not np.isnan(avg) else "n/a"
        
        return total_str, avg_str, str(n), str(year)
    except Exception as e:
        logger.error(f"Error updating KPIs: {e}")
        return "n/a", "n/a", "0", str(year)

@app.callback(
    Output("choropleth-fig", "figure"),
    Input("year-slider", "value"),
    Input("continent-dropdown", "value"),
    Input("country-dropdown", "value"),
    Input("metric-dropdown", "value")
)
def update_choropleth(year, continent, countries, metric):
    """Update choropleth map with ocean background."""
    try:
        d = filter_df(year, continent, countries)
        
        if d.empty:
            return make_empty_figure("No data available for selected filters", height=550)
        
        # Create map
        if "iso_code" in d.columns and d["iso_code"].notna().any():
            fig = px.choropleth(
                d,
                locations="iso_code",
                color=metric,
                hover_name="country",
                color_continuous_scale=px.defaults.color_continuous_scale,
                projection="natural earth"
            )
        else:
            fig = px.choropleth(
                d,
                locations="country",
                locationmode="country names",
                color=metric,
                hover_name="country",
                color_continuous_scale=px.defaults.color_continuous_scale,
                projection="natural earth"
            )
        
        metric_label = "CO₂ (Mt)" if metric == "co2" else "CO₂ per Capita (t)"
        
        fig.update_layout(
            margin=dict(l=0, r=0, t=40, b=0),
            height=580,
            title={
                'text': f'{metric_label} - {year}',
                'x': 0.5,
                'xanchor': 'center',
                'font': {'size': 16, 'color': '#1f2937', 'family': 'Inter'}
            },
            coloraxis_colorbar=dict(
                title=metric_label,
                thickness=15,
                len=0.6,
                x=1.01
            ),
            template="plotly_white",
            geo=dict(
                showframe=False,
                showcoastlines=True,
                coastlinecolor="#94a3b8",
                showcountries=True,
                countrycolor="#e2e8f0",
                projection_type='natural earth',
                bgcolor='#e0f2fe',
                showocean=True,
                oceancolor='#e0f2fe',
                showlakes=True,
                lakecolor='#bfdbfe'
            )
        )
        
        fig.update_traces(marker_line_width=0.5, marker_line_color='#64748b')
        
        return fig
    except Exception as e:
        logger.error(f"Error building map: {e}")
        traceback.print_exc()
        return make_empty_figure("Error building map", height=550)

@app.callback(
    Output("topn-bar", "figure"),
    Input("year-slider", "value"),
    Input("continent-dropdown", "value"),
    Input("metric-dropdown", "value"),
    Input("topn-input", "value")
)
def update_topn(year, continent, metric, topn):
    """Update top N bar chart."""
    try:
        d = filter_df(year, continent, [])
        
        topn_val = max(3, min(int(topn) if topn else 10, 50))
        chart_title = f"Top {topn_val} Countries - {year}"
        
        if metric not in d.columns or d.empty:
            return make_empty_figure("No data available", height=520)
        
        d = d[d[metric] > 0].dropna(subset=[metric])
        
        if d.empty:
            return make_empty_figure("No valid data", height=520)
        
        top = d.nlargest(topn_val, metric)
        
        metric_label = "CO₂ (Mt)" if metric == "co2" else "CO₂ per Capita (t)"
        
        fig = px.bar(
            top,
            x=metric,
            y="country",
            orientation="h",
            color=metric,
            color_continuous_scale=px.defaults.color_continuous_scale,
            template="plotly_white"
        )
        
        fig.update_layout(
            yaxis=dict(autorange="reversed", title="", tickfont=dict(size=11)),
            xaxis=dict(title=metric_label, tickformat=",", title_font=dict(size=12)),
            margin=dict(l=10, r=80, t=50, b=40),
            height=min(max(380, topn_val * 28 + 90), 1200),
            showlegend=False,
            paper_bgcolor='white',
            plot_bgcolor='#fafafa',
            title={
                'text': chart_title,
                'x': 0.0,
                'xanchor': 'left',
                'y': 0.98,
                'yanchor': 'top',
                'font': {'size': 14, 'color': '#1f2937', 'weight': 600},
                'pad': {'l': 0, 't': 0}
            }
        )
        
        fig.update_traces(
            marker_line=dict(width=0.5, color='rgba(0,0,0,0.1)'),
            hovertemplate="<b>%{y}</b><br>" + f"{metric_label}: " + "%{x:,.2f}<extra></extra>"
        )
        
        return fig
    except Exception as e:
        logger.error(f"Error building Top-N: {e}")
        topn_val = int(topn) if topn else 10
        return make_empty_figure("Error", height=520)

@app.callback(
    Output("timeseries-fig", "figure"),
    Input("country-dropdown", "value"),
    Input("metric-dropdown", "value")
)
def update_ts(selected_countries, metric):
    """Update time series."""
    try:
        if not selected_countries:
            latest = df[df["year"] == DEFAULT_YEAR]
            selected_countries = latest.nlargest(5, "co2")["country"].tolist()
        
        if len(selected_countries) > 15:
            selected_countries = selected_countries[:15]
        
        ts = df[df["country"].isin(selected_countries)].copy()
        ts = ts.groupby(["country", "year"], as_index=False)[metric].sum()
        
        if ts.empty:
            return make_empty_figure("No time series data", height=400)
        
        metric_label = "CO₂ (Mt)" if metric == "co2" else "CO₂ per Capita (t)"
        
        fig = px.line(
            ts,
            x="year",
            y=metric,
            color="country",
            template="plotly_white",
            color_discrete_sequence=px.colors.qualitative.Set2
        )
        
        fig.update_layout(
            title={
                'text': f'{metric_label} Over Time',
                'x': 0.5,
                'xanchor': 'center',
                'font': {'size': 15, 'color': '#1f2937'}
            },
            margin=dict(l=10, r=10, t=50, b=10),
            height=400,
            hovermode='x unified',
            legend=dict(
                orientation="v",
                yanchor="top",
                y=0.98,
                xanchor="left",
                x=1.02,
                font=dict(size=10)
            ),
            plot_bgcolor='#fafafa'
        )
        
        fig.update_traces(mode="lines+markers", marker=dict(size=4), line=dict(width=2.5))
        fig.update_xaxes(showgrid=True, gridwidth=0.5, gridcolor='#e5e7eb')
        fig.update_yaxes(showgrid=True, gridwidth=0.5, gridcolor='#e5e7eb')
        
        return fig
    except Exception as e:
        logger.error(f"Error building time series: {e}")
        return make_empty_figure("Error", height=400)

@app.callback(
    Output("scatter-fig", "figure"),
    Input("year-slider", "value"),
    Input("continent-dropdown", "value")
)
def update_scatter(year, continent):
    """Update scatter plot."""
    try:
        d = filter_df(year, continent, [])
        
        if "gdp" not in d.columns or "co2" not in d.columns:
            return make_empty_figure("GDP or CO₂ data not available", height=400)
        
        scatter_df = d[(d["gdp"] > 0) & (d["co2"] > 0)].copy()
        
        if scatter_df.empty:
            return make_empty_figure("No valid data for scatter plot", height=400)
        
        color_col = "continent" if "continent" in scatter_df.columns and not continent else None
        
        fig = px.scatter(
            scatter_df,
            x="gdp",
            y="co2",
            color=color_col,
            hover_name="country",
            size="population" if "population" in scatter_df.columns else None,
            size_max=25,
            template="plotly_white",
            color_discrete_map=CONTINENT_COLORS if color_col else None
        )
        
        fig.update_traces(
            marker=dict(
                line=dict(width=0.5, color='rgba(0,0,0,0.2)'),
                opacity=0.7
            )
        )
        
        fig.update_xaxes(
            type="log",
            title="GDP (log scale)",
            showgrid=True,
            gridwidth=0.5,
            gridcolor='#e5e7eb'
        )
        
        fig.update_yaxes(
            type="log",
            title="CO₂ (Mt, log scale)",
            showgrid=True,
            gridwidth=0.5,
            gridcolor='#e5e7eb'
        )
        
        fig.update_layout(
            title={
                'text': f'GDP vs CO₂ Emissions - {year}',
                'x': 0.5,
                'xanchor': 'center',
                'font': {'size': 15, 'color': '#1f2937'}
            },
            margin=dict(l=10, r=10, t=50, b=10),
            height=400,
            hovermode='closest',
            legend=dict(
                orientation="v",
                yanchor="top",
                y=0.98,
                xanchor="left",
                x=1.02,
                font=dict(size=10)
            ),
            plot_bgcolor='#fafafa'
        )
        
        return fig
    except Exception as e:
        logger.error(f"Error building scatter: {e}")
        traceback.print_exc()
        return make_empty_figure(f"Error: {str(e)}", height=400)

@app.callback(
    Output("year-slider", "value"),
    Output("continent-dropdown", "value"),
    Output("metric-dropdown", "value"),
    Output("topn-input", "value"),
    Input("reset-btn", "n_clicks")
)
def reset_all(n):
    """Reset all filters."""
    return DEFAULT_YEAR, None, "co2", 10

@app.callback(
    Output("download-dataframe-csv", "data"),
    Input("download-csv", "n_clicks"),
    State("year-slider", "value"),
    State("continent-dropdown", "value"),
    State("country-dropdown", "value"),
    prevent_initial_call=True
)
def download_filtered(n_clicks, year, continent, countries):
    """Download filtered data."""
    try:
        d = filter_df(year, continent, countries)
        
        if d.empty:
            logger.warning("No data to download")
            return None
        
        filename = f"co2_emissions_{year}"
        if continent:
            filename += f"_{continent.replace(' ', '_')}"
        filename += ".csv"
        
        return dcc.send_data_frame(d.to_csv, filename=filename, index=False)
    except Exception as e:
        logger.error(f"Error downloading: {e}")
        return None

# ---------- Run ----------
if __name__ == "__main__":
    logger.info(f"🚀 Starting CO₂ Dashboard at http://127.0.0.1:8050")
    logger.info(f"📊 Dataset: {len(df):,} records | {len(COUNTRIES)} countries | {MIN_YEAR}-{MAX_YEAR}")
    app.run(debug=True, port=8050, host='127.0.0.1')