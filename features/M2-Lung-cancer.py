import streamlit as st
import pandas as pd
import joblib
from streamlit_lottie import st_lottie
import requests

# Load the trained model

model = joblib.load('Trained_models/lung_cancer_model1.pkl')
st.warning('⚠️Note: This Lung Cancer prediction is powered by Machine Learning from PreMedix. Please use the results responsibly and seek professional medical advice if needed.')

# App Title
st.header("🫁 Lung Cancer Risk Prediction",divider='rainbow')

with st.expander('What is Lung Cancer Prediction App?'):
    st.write('The Lung Cancer Prediction App is a Machine Learning based simple and user-friendly tool designed to help you assess your risk of lung cancer. By entering basic health details like your age, smoking habits, and symptoms, the app provides an instant prediction based on advanced technology. It is easy to use, visually appealing, and helps you stay informed about your lung health.')
# Symptom Details
st.write("Please provide your health details below to get a prediction on your lung cancer risk.") 

# Collect user inputs with improved interactivity
st.subheader("Please enter your details:")
with st.container(border=True):
    st.write("### Personal Information")
    gender = st.radio("Gender", ["M", "F"])
    age = st.slider("Age", min_value=0, max_value=100, value=30, step=1)
    
    st.write("### Lifestyle Factors")
    smoking = st.select_slider("Smoking Habit", options=[1, 2], format_func=lambda x: "Yes" if x == 1 else "No")
    alcohol_consuming = st.select_slider("Alcohol Consumption", options=[1, 2], format_func=lambda x: "Yes" if x == 1 else "No")
    
    st.write("### Health Symptoms")
    yellow_fingers = st.checkbox("Do you have yellow fingers?")
    anxiety = st.checkbox("Do you experience anxiety?")
    peer_pressure = st.checkbox("Are you under peer pressure?")
    chronic_disease = st.checkbox("Do you have any chronic disease?")
    fatigue = st.checkbox("Do you often feel fatigued?")
    allergy = st.checkbox("Do you have allergies?")
    wheezing = st.checkbox("Do you experience wheezing?")
    coughing = st.checkbox("Do you have a persistent cough?")
    shortness_of_breath = st.checkbox("Do you experience shortness of breath?")
    swallowing_difficulty = st.checkbox("Do you have difficulty swallowing?")
    chest_pain = st.checkbox("Do you experience chest pain?")
    
submit_button = st.button(label="🚀 Predict Lung Cancer Risk")

if submit_button:
    # Create input data
    input_data = pd.DataFrame([{
        "GENDER": gender,
        "AGE": age,
        "SMOKING": smoking,
        "YELLOW_FINGERS": int(yellow_fingers),
        "ANXIETY": int(anxiety),
        "PEER_PRESSURE": int(peer_pressure),
        "CHRONIC DISEASE": int(chronic_disease),
        "FATIGUE": int(fatigue),
        "ALLERGY ": int(allergy),
        "WHEEZING": int(wheezing),
        "ALCOHOL CONSUMING": alcohol_consuming,
        "COUGHING": int(coughing),
        "SHORTNESS OF BREATH": int(shortness_of_breath),
        "SWALLOWING DIFFICULTY": int(swallowing_difficulty),
        "CHEST PAIN": int(chest_pain)
    }])

    # Preprocessing: Ensure correct column types before prediction
    categorical_cols = ['GENDER', 'SMOKING', 'YELLOW_FINGERS', 'ANXIETY', 'PEER_PRESSURE',
                        'CHRONIC DISEASE', 'FATIGUE', 'ALLERGY ', 'WHEEZING',
                        'ALCOHOL CONSUMING', 'COUGHING', 'SHORTNESS OF BREATH',
                        'SWALLOWING DIFFICULTY', 'CHEST PAIN']
    input_data[categorical_cols] = input_data[categorical_cols].astype('category')

    # Prediction
    prediction = model.predict(input_data)[0]
    
    # Display prediction result with interactivity
    st.markdown("---")
    st.write("### Prediction Result:")
    if prediction == 1:
        st.error("⚠️ **High Risk of Lung Cancer Detected.**")
        st.warning("Please consult a healthcare professional immediately.")
        st.progress(80)  # High risk progress bar
    else:
        st.success("✅ **Low Risk of Lung Cancer.**")
        st.write("You seem to have a lower risk, but regular health checkups are always recommended.")
        st.progress(30)  # Low risk progress bar

