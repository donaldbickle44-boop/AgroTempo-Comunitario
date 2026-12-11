from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "sample_synthetic_weather.csv"
OUT = ROOT / "data" / "weather_clean.csv"

def clean_weather(input_path=RAW, output_path=OUT):
    df = pd.read_csv(input_path, parse_dates=["date"])
    required = ["date", "municipality", "temperature_c", "precipitation_mm", "humidity_pct", "wind_kmh"]
    missing = [c for c in required if c not in df.columns]
    if missing:
        raise ValueError(f"Colunas obrigatórias ausentes: {missing}")
    df = df[required].copy()
    df = df.drop_duplicates()
    for col in ["temperature_c", "precipitation_mm", "humidity_pct", "wind_kmh"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    df = df.dropna(subset=["date", "municipality"])
    df = df[(df["precipitation_mm"] >= 0) & (df["humidity_pct"].between(0, 100))]
    df = df.sort_values("date")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(output_path, index=False)
    return df

if __name__ == "__main__":
    cleaned = clean_weather()
    print(f"Dataset tratado: {len(cleaned)} linhas -> {OUT}")
