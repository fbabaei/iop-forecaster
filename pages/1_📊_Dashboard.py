import streamlit as st
import plotly.express as px
from sklearn.ensemble import IsolationForest

st.title("📊 IOP Dashboard")

if "data" not in st.session_state:
    st.warning("⚠️ Upload data first on the Data Upload page.")
    st.stop()

df = st.session_state["data"].copy()

# Anomaly detection
model = IsolationForest(contamination=0.05, random_state=42)
df["anomaly"] = model.fit_predict(df[["iop"]])
df["anomaly"] = df["anomaly"].map({1: "Normal", -1: "Anomaly"})

# KPI metrics
col1, col2, col3 = st.columns(3)
col1.metric("Average IOP", f"{df['iop'].mean():.2f}")
col2.metric("Max IOP", f"{df['iop'].max():.2f}")
col3.metric("Anomalies Detected", f"{(df['anomaly']=='Anomaly').sum()}")

# Histogram
fig = px.histogram(df, x="iop", color="anomaly", nbins=30, title="IOP Distribution")
st.plotly_chart(fig, use_container_width=True)
