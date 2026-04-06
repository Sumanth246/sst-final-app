import streamlit as st
import requests

API_URL = "https://sst-final-app.onrender.com"

st.title("🌊 Sea Surface Temperature Forecast")

lat = st.slider("Latitude", -90.0, 90.0, 10.0)
lon = st.slider("Longitude", -180.0, 180.0, 80.0)

if st.button("Predict SST"):
    response = requests.get(f"{API_URL}/predict?lat={lat}&lon={lon}")

    if response.status_code == 200:
        data = response.json()
        st.success(f"🌡️ Predicted SST: {data['predicted_sst']:.2f} °C")
    else:
        st.error(response.json())