"""Treina baseline de regressão para temperatura do dia seguinte.
ATENÇÃO: com a amostra sintética, o resultado é apenas demonstração acadêmica.
Não usar para decisões agrícolas reais.
"""
from pathlib import Path
import json
import joblib
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "sample_synthetic_weather.csv"
MODEL_DIR = ROOT / "models"
MODEL_DIR.mkdir(exist_ok=True)

df = pd.read_csv(DATA, parse_dates=["date"]).sort_values("date")
required = {"date", "temperature_c", "precipitation_mm", "humidity_pct"}
missing = required - set(df.columns)
if missing:
    raise ValueError(f"Colunas ausentes: {sorted(missing)}")

# Features conhecidas no dia t; alvo é temperatura do dia t+1.
df["target_next_temp_c"] = df["temperature_c"].shift(-1)
df["month"] = df["date"].dt.month
df["day_of_year"] = df["date"].dt.dayofyear
df["temp_lag1"] = df["temperature_c"]
df["precip_lag1"] = df["precipitation_mm"]
df["humidity_lag1"] = df["humidity_pct"]
data = df.dropna().copy()
features = ["month", "day_of_year", "temp_lag1", "precip_lag1", "humidity_lag1"]
if len(data) < 20:
    raise ValueError("Poucos registros para uma avaliação temporal minimamente útil.")

# Divisão cronológica, sem embaralhar: últimos 20% ficam para teste.
split = int(len(data) * 0.8)
train, test = data.iloc[:split], data.iloc[split:]
X_train, y_train = train[features], train["target_next_temp_c"]
X_test, y_test = test[features], test["target_next_temp_c"]

model = RandomForestRegressor(n_estimators=200, random_state=42, min_samples_leaf=2)
model.fit(X_train, y_train)
pred = model.predict(X_test)
metrics = {
    "mae_c": float(mean_absolute_error(y_test, pred)),
    "rmse_c": float(np.sqrt(mean_squared_error(y_test, pred))),
    "r2": float(r2_score(y_test, pred)),
    "train_rows": int(len(train)),
    "test_rows": int(len(test)),
    "target": "temperatura do próximo registro/dia (°C)",
    "data_notice": "Dados sintéticos; métricas não representam desempenho real."
}
joblib.dump({"model": model, "features": features}, MODEL_DIR / "temperatura_next_day.joblib")
(MODEL_DIR / "metrics.json").write_text(json.dumps(metrics, indent=2, ensure_ascii=False), encoding="utf-8")
print(json.dumps(metrics, indent=2, ensure_ascii=False))
print(f"Modelo salvo em {MODEL_DIR / 'temperatura_next_day.joblib'}")
