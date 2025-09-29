import streamlit as st
import pandas as pd
import numpy as np
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense
from sklearn.preprocessing import MinMaxScaler
import plotly.express as px

st.title("🔮 IOP Forecast")

if "data" not in st.session_state:
    st.warning("⚠️ Upload data first on the Data Upload page.")
    st.stop()

df = st.session_state["data"].copy()

# Preprocessing
scaler = MinMaxScaler()
iop_scaled = scaler.fit_transform(df["iop"].values.reshape(-1,1))

# Create sequences
def create_sequences(data, seq_length):
    x, y = [], []
    for i in range(len(data)-seq_length):
        x.append(data[i:i+seq_length])
        y.append(data[i+seq_length])
    return np.array(x), np.array(y)

SEQ_LEN = 10
X, y = create_sequences(iop_scaled, SEQ_LEN)

# Build a small LSTM
model = Sequential()
model.add(LSTM(50, activation='relu', input_shape=(X.shape[1], 1)))
model.add(Dense(1))
model.compile(optimizer='adam', loss='mse')

# Train model
model.fit(X, y, epochs=10, verbose=0)

# Forecast next 10 points
input_seq = iop_scaled[-SEQ_LEN:].reshape(1, SEQ_LEN, 1)
forecast = []
for _ in range(10):
    pred = model.predict(input_seq, verbose=0)
    forecast.append(pred[0,0])
    input_seq = np.append(input_seq[:,1:,:],[[[pred[0,0]]]], axis=1)

forecast = scaler.inverse_transform(np.array(forecast).reshape(-1,1))
forecast_dates = pd.date_range(start=df["timestamp"].max(), periods=10+1, freq="D")[1:]
forecast_df = pd.DataFrame({"timestamp": forecast_dates, "forecast_iop": forecast.flatten()})

fig = px.line(df, x="timestamp", y="iop", title="IOP Forecast vs Actual")
fig.add_scatter(x=forecast_df["timestamp"], y=forecast_df["forecast_iop"], mode="lines+markers", name="Forecast")
st.plotly_chart(fig, use_container_width=True)
