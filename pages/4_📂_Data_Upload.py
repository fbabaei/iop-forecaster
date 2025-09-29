import streamlit as st
import pandas as pd

st.title("📂 Upload IOP Data")
uploaded_file = st.file_uploader("Upload CSV (columns: timestamp, iop)", type=["csv"])

if uploaded_file:
    df = pd.read_csv(uploaded_file, parse_dates=["timestamp"])
    st.session_state["data"] = df
    st.success("✅ File uploaded successfully!")
    st.dataframe(df.head())
else:
    st.info("Please upload a CSV file to start analysis.")
