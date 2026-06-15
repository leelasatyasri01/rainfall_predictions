
import streamlit as st
import joblib
import numpy as np

model = joblib.load("rainfall_model.pkl")

st.set_page_config(
    page_title="Rainfall Prediction",
    page_icon="🌧️"
)

st.title("🌧️ Rainfall Prediction System")

st.write("Enter weather details below")

temperature = st.slider("Temperature (°C)", 0, 50, 30)
humidity = st.slider("Humidity (%)", 0, 100, 80)
windspeed = st.slider("Wind Speed", 0, 50, 10)
cloudcover = st.slider("Cloud Cover (%)", 0, 100, 90)
pressure = st.slider("Pressure (hPa)", 900, 1100, 1008)

if st.button("Predict Rainfall"):

    data = np.array([[
        temperature,
        humidity,
        windspeed,
        cloudcover,
        pressure
    ]])

    prediction = model.predict(data)

    if prediction[0] == 1:
        st.success("🌧️ Rainfall Expected")
    else:
        st.warning("☀️ No Rainfall Expected")
