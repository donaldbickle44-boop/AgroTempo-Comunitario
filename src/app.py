from pathlib import Path
import pandas as pd
import streamlit as st
import plotly.express as px

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "sample_synthetic_weather.csv"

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
c1,c2,c3=st.columns(3)
c1.metric("Temperatura média", f"{filtered.temperature_c.mean():.1f} °C")
c2.metric("Precipitação acumulada", f"{filtered.precipitation_mm.sum():.1f} mm")
c3.metric("Umidade média", f"{filtered.humidity_pct.mean():.1f}%")
st.subheader("Série diária de temperatura")
st.plotly_chart(px.line(filtered, x="date", y="temperature_c", labels={"date":"Data","temperature_c":"Temperatura (°C)"}), use_container_width=True)
st.subheader("Precipitação diária")
st.plotly_chart(px.bar(filtered, x="date", y="precipitation_mm", labels={"date":"Data","precipitation_mm":"Precipitação (mm)"}), use_container_width=True)
st.subheader("Distribuição da temperatura")
st.plotly_chart(px.histogram(filtered, x="temperature_c", nbins=30, labels={"temperature_c":"Temperatura (°C)"}), use_container_width=True)
st.info("A base exibida foi gerada artificialmente para testar o fluxo e a interface. Substitua por dados públicos reais, documente a fonte e refaça a análise antes de qualquer conclusão.")
st.download_button("Baixar dados da amostra", filtered.to_csv(index=False).encode("utf-8"), "amostra_agrotempo.csv", "text/csv")
