from pathlib import Path
import pandas as pd
import streamlit as st
import plotly.express as px

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "sample_synthetic_weather.csv"
MODEL_PATH = ROOT / "models" / "temperatura_next_day.joblib"

st.set_page_config(page_title="AgroTempo Comunitário", page_icon="🌦️", layout="wide")
st.title("🌦️ AgroTempo Comunitário")
st.caption("Protótipo acadêmico — demonstração com dados SINTÉTICOS, não observações reais nem previsão operacional.")

df = pd.read_csv(DATA, parse_dates=["date"])
min_d, max_d = df.date.min().date(), df.date.max().date()
start, end = st.sidebar.date_input("Período", value=(min_d, max_d), min_value=min_d, max_value=max_d)
if isinstance(start, tuple):
    start, end = start
filtered = df[(df.date.dt.date >= start) & (df.date.dt.date <= end)]
if filtered.empty:
    st.warning("Nenhum registro no intervalo selecionado.")
    st.stop()

c1, c2, c3 = st.columns(3)
c1.metric("Temperatura média", f"{filtered.temperature_c.mean():.1f} °C")
c2.metric("Precipitação acumulada", f"{filtered.precipitation_mm.sum():.1f} mm")
c3.metric("Umidade média", f"{filtered.humidity_pct.mean():.1f}%")

st.subheader("Série diária de temperatura")
st.plotly_chart(px.line(filtered, x="date", y="temperature_c", labels={"date": "Data", "temperature_c": "Temperatura (°C)"}), use_container_width=True)
st.subheader("Precipitação diária")
st.plotly_chart(px.bar(filtered, x="date", y="precipitation_mm", labels={"date": "Data", "precipitation_mm": "Precipitação (mm)"}), use_container_width=True)
st.subheader("Distribuição da temperatura")
st.plotly_chart(px.histogram(filtered, x="temperature_c", nbins=30, labels={"temperature_c": "Temperatura (°C)"}), use_container_width=True)

st.info("A base exibida foi gerada artificialmente para testar o fluxo e a interface. Substitua por dados públicos reais, documente a fonte e refaça a análise antes de qualquer conclusão.")
st.download_button("Baixar dados da amostra", filtered.to_csv(index=False).encode("utf-8"), "amostra_agrotempo.csv", "text/csv")

st.divider()
st.header("Estimativa demonstrativa de temperatura")
st.warning("Este modelo foi treinado com dados sintéticos. A estimativa é apenas uma demonstração técnica e não é previsão meteorológica real nem deve orientar decisões agrícolas.")
if not MODEL_PATH.exists():
    st.info("Modelo ainda não treinado neste ambiente. No terminal, na pasta do projeto, execute: py src/train_model.py")
else:
    import joblib
    bundle = joblib.load(MODEL_PATH)
    model = bundle["model"]
    features = bundle["features"]
    with st.form("prediction_form"):
        pred_date = st.date_input("Data de referência", value=max_d)
        temp_now = st.number_input("Temperatura atual (°C)", min_value=-20.0, max_value=60.0, value=24.0, step=0.5)
        rain_now = st.number_input("Precipitação do dia (mm)", min_value=0.0, max_value=1000.0, value=0.0, step=1.0)
        humidity_now = st.slider("Umidade relativa (%)", min_value=0, max_value=100, value=70)
        submitted = st.form_submit_button("Calcular estimativa")
    if submitted:
        row = pd.DataFrame([{
            "month": pd.Timestamp(pred_date).month,
            "day_of_year": pd.Timestamp(pred_date).dayofyear,
            "temp_lag1": float(temp_now),
            "precip_lag1": float(rain_now),
            "humidity_lag1": float(humidity_now),
        }])[features]
        estimate = float(model.predict(row)[0])
        st.metric("Temperatura estimada para o próximo registro/dia", f"{estimate:.1f} °C")
        st.caption("Resultado do modelo baseline Random Forest treinado na amostra sintética do repositório.")
