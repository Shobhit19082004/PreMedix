import streamlit as st
import firebase_admin
from firebase_admin import credentials, firestore
import pandas as pd
import joblib
import os

# Firebase Setup
if not firebase_admin._apps:
    cred = credentials.Certificate("features/.streamlit/premedix-1f77e-firebase-adminsdk-fbsvc-26cbf3831f.json")  # Apna Firebase JSON key file yaha rakho
    firebase_admin.initialize_app(cred)

db = firestore.client()

# App Title
st.header("🩺 Multi-Disease Predictive System", divider='rainbow')
with st.expander('What is Multi-Disease Predictive System?'):
    st.write('The Multi-Disease Predictive System is a Machine Learning based simple and user-friendly tool designed to help you assess your risk of multiple diseases. By entering basic health details like your age, symptoms, and medical history, the app provides an instant prediction based on advanced technology. It is easy to use, visually appealing, and helps you stay informed about your health.')
# Model Selection
selected_app = st.selectbox(
    "Choose a Model",
    ["Heart Disease Prediction", "Lung Cancer Prediction","Brain Stroke Prediction", "Parkinson Disease Prediction", "Diabetes Prediction"]
)

st.session_state["selected_model"] = selected_app  # Store user selection

# Define model paths
model_paths = {
    "Heart Disease Prediction": "features/M1-Heart-Prediction.py",
    "Lung Cancer Prediction": "features/M2-Lung-cancer.py",
    "Brain Stroke Prediction": "features/M5-Brain-Stroke-Prediction.py",
    "Parkinson Disease Prediction": "features/M3-Parkinson-Disease.py",
    "Diabetes Prediction": "features/M4-Diabetes-Prediction.py",
}

if selected_app in model_paths:
    exec(open(model_paths[selected_app], encoding="utf-8").read())

# After prediction, ask for user confirmation
st.markdown("---")
st.write("## Confirm Your Diagnosis")

# User Input Form
with st.form("user_feedback"):
    name = st.text_input("Enter your Name:")
    has_disease = st.radio("What is predicted, do you have the disease?", ["Yes", "No"])
    severity = st.selectbox("Select Severity Level (if applicable)", ["None", "Low", "Medium", "High"])
    
    confirm_button = st.form_submit_button("✅ Confirm and Save")

# Store Data in Firebase
if confirm_button:
    user_data = {
        "name": name,
        "selected_model": st.session_state["selected_model"],
        "has_disease": has_disease,
        "severity": severity
    }
    
    db.collection("user_predictions").add(user_data)
    st.success("✅ Your response has been saved successfully!")
