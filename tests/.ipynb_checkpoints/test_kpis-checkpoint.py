import sys
import importlib
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

# import your app module
app_mod = importlib.import_module("app")

DATA_PATH = ROOT / "data" / "cleaned_global_co2.csv"

def _get_main_df():
    """
    Prefer dataframe exposed by app module (app.df). If missing, fall back to CSV.
    Returns a pandas DataFrame.
    """
    if hasattr(app_mod, "df"):
        return getattr(app_mod, "df").copy()
    # fallback to reading CSV
    return pd.read_csv(DATA_PATH)

def test_filtering_behaviour_by_year():
    """
    Ensure that filtering logic (done here) matches what's in the CSV.
    This test does not call filter_df on the module; it instead verifies that
    selecting rows by year yields a reasonably large country set.
    """
    df = _get_main_df()
    assert not df.empty, "Main dataframe is empty"
    years = sorted(df["year"].dropna().unique())
    latest = years[-1]
    filtered = df[df["year"] == latest]
    assert filtered["country"].nunique() >= 20, "Too few countries in latest year (possible filtering issue)"

def test_kpi_total_matches_csv():
    """
    Compare total CO2 computed from the dataframe we loaded to a CSV read (sanity check).
    """
    df_module = _get_main_df()
    df_csv = pd.read_csv(DATA_PATH)

    latest_module = sorted(df_module["year"].dropna().unique())[-1]
    latest_csv = sorted(df_csv["year"].dropna().unique())[-1]
    latest = min(latest_module, latest_csv)

    total_module = df_module[df_module["year"] == latest]["co2"].sum()
    total_csv = df_csv[df_csv["year"] == latest]["co2"].sum()


    tolerance = abs(total_csv) * 1e-4 + 1e-9
    assert abs(total_module - total_csv) <= tolerance, f"Totals mismatch for year {latest}: {total_module} vs {total_csv}"
