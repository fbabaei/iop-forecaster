import streamlit as st
import plotly.express as px

st.title("📈 IOP Trends Over Time")

if "data" not in st.session_state:
    st.warning("⚠️ Upload data first on the Data Upload page.")
    st.stop()

df = st.session_state["data"].copy()
fig = px.line(df, x="timestamp", y="iop", title="IOP Over Time", markers=True)
st.plotly_chart(fig, use_container_width=True)
