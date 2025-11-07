# Global CO₂ Emissions Dashboard — UI Specification

## 🎯 Purpose
Interactive visualization of historical global CO₂ emissions and related indicators.

## 🧱 Main Sections
1️⃣ Header — Title and subtitle.  
2️⃣ Sidebar — Interactive filters (Year slider, Continent dropdown, Country multi-select, Metric toggle, Top-N input).  
3️⃣ KPI Row — Cards for Total CO₂, Avg per-capita CO₂, Country count, Year.  
4️⃣ Charts Area — Choropleth Map, Top-N Bar, Time Series, GDP vs CO₂ Scatter.  
5️⃣ Insights Panel — Narrative text and download buttons.  
6️⃣ Footer — Source and license.

## 🎨 Visual Theme
- Color Palette: #0C4B8C (primary), #5DADE2, #E74C3C, #2ECC71, #F1C40F  
- Font: Inter / system sans-serif.  
- Layout: Sidebar (left) + Main content grid.  
- Light background (#f6f8fa), white cards, rounded corners.

## 🧭 User Flow
1️⃣ Select Year → updates all charts and KPIs.  
2️⃣ Choose Continent or Countries → filters data.  
3️⃣ Change Metric → updates units and color scales.  
4️⃣ Adjust Top N → bar chart rank.  
5️⃣ Reset → default view.  
6️⃣ Download → filtered CSV or charts.

## 🧩 Component List
| Section | Element | Purpose |
|----------|----------|----------|
| Header | Title | identify dashboard |
| Sidebar | Year Slider | select time period |
| Sidebar | Continent Dropdown | filter continent |
| Sidebar | Country Selector | compare countries |
| Sidebar | Metric Dropdown | toggle metrics |
| Sidebar | Top-N Input | limit rank |
| Main | Choropleth Map | global distribution |
| Main | Top Emitters Bar | ranking view |
| Main | Line Chart | temporal trends |
| Main | Scatter | GDP–CO₂ correlation |
| Footer | Attribution | source info |

## 📄 Deliverable
- `app/prototype.html`
- `docs/ui_spec.md`
