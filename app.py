import streamlit as st

st.set_page_config(
    page_title="IOP Anomaly & Forecast Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.sidebar.title("Navigation")
page = st.sidebar.radio("Go to", ["📂 Data Upload", "📊 Dashboard", "📈 Trends", "🔮 Forecast"])
st.sidebar.markdown("---")

# Dynamically import pages
if page == "📂 Data Upload":
    from pages import _Data_Upload
elif page == "📊 Dashboard":
    from pages import _Dashboard
elif page == "📈 Trends":
    from pages import _Trends
elif page == "🔮 Forecast":
    from pages import _Forecast
