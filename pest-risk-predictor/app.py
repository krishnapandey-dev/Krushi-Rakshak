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
