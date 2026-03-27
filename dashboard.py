import streamlit as st
import pandas as pd
import requests
import numpy as np
from sklearn.linear_model import LinearRegression
import plotly.express as px
import folium
from folium.plugins import HeatMap
from streamlit_folium import st_folium

st.set_page_config(page_title="EcoSmart Gabès", layout="wide")

st.title("🌍 EcoSmart Gabès AI Dashboard")

# موقع قابس
lat, lon = 33.88, 10.10

# API
weather_url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current=temperature_2m,relative_humidity_2m"
air_url = f"https://air-quality-api.open-meteo.com/v1/air-quality?latitude={lat}&longitude={lon}&current=pm2_5,pm10,carbon_monoxide,nitrogen_dioxide"

weather = requests.get(weather_url).json()
air = requests.get(air_url).json()

# بيانات حقيقية
temp = weather["current"]["temperature_2m"]
hum = weather["current"]["relative_humidity_2m"]

pm25 = air["current"]["pm2_5"]
pm10 = air["current"]["pm10"]
co = air["current"]["carbon_monoxide"]
no2 = air["current"]["nitrogen_dioxide"]

# عرض البيانات
col1, col2 = st.columns(2)

with col1:
    st.metric("🌡 Temperature", f"{temp} °C")
    st.metric("💧 Humidity", f"{hum} %")

with col2:
    st.metric("☣ PM2.5", pm25)
    st.metric("☣ PM10", pm10)
    st.metric("CO", co)
    st.metric("NO2", no2)

# بيانات تاريخية
years = np.array([1973,1980,1990,2000,2010,2020,2024])
pollution = np.array([20,30,45,55,70,65,60])

# AI
model = LinearRegression()
model.fit(years.reshape(-1,1), pollution)

future = np.array([2025,2030,2040]).reshape(-1,1)
pred = model.predict(future)

st.subheader("🤖 AI Predictions")
st.write(f"2025: {round(pred[0],2)}")
st.write(f"2030: {round(pred[1],2)}")
st.write(f"2040: {round(pred[2],2)}")

# رسم بياني
df = pd.DataFrame({"Year": years, "Pollution": pollution})
fig = px.line(df, x="Year", y="Pollution", markers=True)
st.plotly_chart(fig, use_container_width=True)

# خريطة التلوث
st.subheader("🗺 Pollution Map")

points = [
    [33.88, 10.10, 80],
    [33.90, 10.12, 70],
    [33.85, 10.08, 90],
    [33.87, 10.15, 60],
    [33.89, 10.05, 85]
]

m = folium.Map(location=[33.88, 10.10], zoom_start=10)
HeatMap(points).add_to(m)

st_folium(m, width=700)