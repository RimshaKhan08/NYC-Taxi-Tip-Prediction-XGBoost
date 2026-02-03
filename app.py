# app.py
import streamlit as st
import pandas as pd
import joblib
from datetime import datetime

# -----------------------------
# Load model and zone lookup
# -----------------------------
model = joblib.load("xgb_tip_model.pkl")
taxi_zones = pd.read_csv("taxi_zone_lookup.csv")

# Clean zones
taxi_zones = taxi_zones.dropna(subset=["Zone", "LocationID"])
taxi_zones["Zone"] = taxi_zones["Zone"].astype(str)

zone_mapping = dict(zip(taxi_zones["Zone"], taxi_zones["LocationID"]))
zones_list = sorted(zone_mapping.keys())

# -----------------------------
# Helper function
# -----------------------------
def predict_tip(features):
    df = pd.DataFrame([features])
    return round(model.predict(df)[0], 2)

# -----------------------------
# Streamlit UI
# -----------------------------
st.set_page_config(page_title="NYC Taxi Tip Predictor", page_icon="🚖")
st.title("🚖 NYC Taxi Tip Predictor")
st.write("Fill in the **actual trip details** to predict the tip amount.")

# -----------------------------
# Location selection (searchable dropdown)
# -----------------------------
pickup_zone = st.selectbox("Pickup Zone (searchable)", zones_list)
dropoff_zone = st.selectbox("Dropoff Zone (searchable)", zones_list)

# -----------------------------
# Trip details
# -----------------------------
passenger_count = st.number_input("Number of Passengers", 1, 8, 1)
trip_distance = st.number_input("Trip Distance (miles)", min_value=0.1, value=2.0)
trip_duration = st.number_input("Trip Duration (minutes)", min_value=1.0, value=10.0)

fare_amount = st.number_input("Fare Amount ($)", min_value=0.0, value=10.0)
extra = st.number_input("Extra Charges ($)", min_value=0.0, value=0.0)

# -----------------------------
# Payment & rate info
# -----------------------------
payment_type = st.selectbox(
    "Payment Type",
    {
        1: "Credit Card",
        2: "Cash",
        3: "No Charge",
        4: "Dispute",
        5: "Unknown",
        6: "Voided Trip"
    }.keys(),
    format_func=lambda x: {
        1: "Credit Card",
        2: "Cash",
        3: "No Charge",
        4: "Dispute",
        5: "Unknown",
        6: "Voided Trip"
    }[x]
)

RatecodeID = st.selectbox(
    "Rate Code",
    {
        1: "Standard rate",
        2: "JFK",
        3: "Newark",
        4: "Nassau/Westchester",
        5: "Negotiated fare",
        6: "Group ride"
    }.keys(),
    format_func=lambda x: {
        1: "Standard rate",
        2: "JFK",
        3: "Newark",
        4: "Nassau/Westchester",
        5: "Negotiated fare",
        6: "Group ride"
    }[x]
)

# -----------------------------
# Date & time
# -----------------------------
pickup_date = st.date_input("Pickup Date", datetime.today())
pickup_hour = st.number_input("Pickup Hour (0–23)", 0, 23, datetime.now().hour)

# -----------------------------
# Prediction
# -----------------------------
if st.button("Predict Tip 💰"):
    features = {
        "passenger_count": passenger_count,
        "trip_distance": trip_distance,
        "RatecodeID": RatecodeID,
        "PULocationID": zone_mapping[pickup_zone],
        "DOLocationID": zone_mapping[dropoff_zone],
        "payment_type": payment_type,
        "fare_amount": fare_amount,
        "extra": extra,
        "pickup_hour": pickup_hour,
        "pickup_day": pickup_date.weekday(),
        "pickup_month": pickup_date.month,
        "trip_duration": trip_duration
    }

    tip = predict_tip(features)
    st.success(f"💰 Estimated Tip: **${tip}**")
