"""Predição demonstrativa usando o modelo treinado."""
from pathlib import Path
import joblib
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
bundle = joblib.load(ROOT / "models" / "temperatura_next_day.joblib")
model, features = bundle["model"], bundle["features"]

def predict_next_temperature(date, temperature_c, precipitation_mm, humidity_pct):
    row = pd.DataFrame([{
        "month": pd.Timestamp(date).month,
        "day_of_year": pd.Timestamp(date).dayofyear,
        "temp_lag1": float(temperature_c),
        "precip_lag1": float(precipitation_mm),
        "humidity_lag1": float(humidity_pct),
    }])[features]
    return float(model.predict(row)[0])

if __name__ == "__main__":
    print("Estimativa sintética para demonstração:", round(
        predict_next_temperature("2026-01-15", 24, 0, 70), 2), "°C")
    print("Não usar como previsão meteorológica operacional.")
