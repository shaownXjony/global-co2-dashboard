from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data" / "cleaned_global_co2.csv"

REQUIRED_COLUMNS = {"country", "year", "co2", "co2_per_capita"}

def test_cleaned_csv_exists():
    assert DATA_PATH.exists(), f"Cleaned CSV not found at {DATA_PATH}"

def test_required_columns_present():
    df = pd.read_csv(DATA_PATH)
    missing = REQUIRED_COLUMNS - set(df.columns)
    assert not missing, f"Missing required columns: {missing}"

def test_years_and_country_coverage():
    df = pd.read_csv(DATA_PATH)
    years = sorted(df["year"].dropna().unique())
    assert len(years) > 0, "No years present in cleaned CSV"
    latest = years[-1]
    n_countries_latest = df[df["year"] == latest]["country"].nunique()
    assert n_countries_latest >= 50, f"Suspiciously small country coverage in latest year: {n_countries_latest}"

def test_numeric_ranges():
    df = pd.read_csv(DATA_PATH)
    co2_bad = df[df["co2"].notna() & (df["co2"] < 0)]
    assert co2_bad.shape[0] == 0, "Found negative CO2 values"
    if "population" in df.columns:
        pop_bad = df[df["population"].notna() & (df["population"] < 0)]
        assert pop_bad.shape[0] == 0, "Found negative population values"
