import streamlit as st
import pandas as pd
import joblib
from datetime import date, timedelta

# -----------------------------
# Load trained model & encoders
# -----------------------------
model = joblib.load("pest_risk_model.pkl")
le_district = joblib.load("district_encoder.pkl")
le_stage = joblib.load("stage_encoder.pkl")

# -----------------------------
# App Title
# -----------------------------
st.set_page_config(page_title="Rice Pest Risk Predictor", layout="centered")
st.title("Rice Pest Risk Predictor")

# -----------------------------
# Date limits (last 1 year only)
# -----------------------------
today = date.today()
min_date = today - timedelta(days=365)

# -----------------------------
# User Inputs
# -----------------------------
district = st.selectbox(
    "Select District",
    sorted(le_district.classes_)
)

crop_stage = st.selectbox(
    "Select Crop Stage",
    sorted(le_stage.classes_)
)

selected_date = st.date_input(
    "Select Date",
    value=today,
    min_value=min_date,
    max_value=today
)

# -----------------------------
