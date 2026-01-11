import streamlit as st
import numpy as np
import joblib
import os

# -----------------------------
# Load model & scaler safely
# -----------------------------
MODEL_PATH = "scholarship_model.pkl"
SCALER_PATH = "scaler.pkl"

if os.path.exists(MODEL_PATH) and os.path.exists(SCALER_PATH):
    model = joblib.load(MODEL_PATH)
    scaler = joblib.load(SCALER_PATH)
else:
    st.error("❌ Model or scaler file not found! Make sure 'scholarship_model.pkl' and 'scaler.pkl' exist.")
    st.stop()  # Stop the app if files are missing

# -----------------------------
# Page Config
# -----------------------------
st.set_page_config(
    page_title="Scholarship Eligibility Predictor",
    layout="centered",
    page_icon="🎓"
)

# -----------------------------
# Custom CSS for styling
# -----------------------------
st.markdown("""
<style>
/* Background Gradient */
.stApp {
    background: linear-gradient(135deg, #f0f7ff, #fff0f8, #fffbe6);
    font-family: 'Segoe UI', sans-serif;
}

/* Main content cards */
div.stExpander {
    background: rgba(255,255,255,0.95);
    border-radius: 20px;
    padding: 20px;
    box-shadow: 0 10px 30px rgba(0,0,0,0.1);
    margin-bottom: 20px;
    transition: transform 0.3s;
}
div.stExpander:hover {
    transform: scale(1.02);
}

/* Headings */
h1, h2, h3, h4 {
    color: #3b5bdb;
    font-weight: 700;
}
h1 {
    text-align: center;
    font-size: 38px;
}
h3 {
    border-left: 5px solid #748ffc;
    padding-left: 12px;
}

/* Buttons */
.stButton>button {
    background: linear-gradient(90deg, #ff7eb9, #ff758c);
    color: white;
    font-size: 18px;
    font-weight: 600;
    bor
