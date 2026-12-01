import streamlit as st
import pandas as pd
import pickle

# Load the SVC model
def load_model():
    with open("Trained_models/rfc_pickle.pkl", "rb") as file:
        model = pickle.load(file)
    return model

model = load_model()
st.warning('⚠️Note: This Diabetes prediction is powered by Machine Learning from PreMedix. Please use the results responsibly and seek professional medical advice if needed.')

# App title and description
st.header("🍦Diabetes Prediction App",divider='rainbow')

with st.expander('what is Diabetes Prediction App?'):
    st.write('The Diabetes Prediction App is a Machine Learning based simple and user-friendly tool designed to help you assess your risk of diabetes. By entering basic health details like your age, glucose levels, and symptoms, the app provides an instant prediction based on advanced technology. It is easy to use, visually appealing, and helps you stay informed about your health.')

# Symptom Details
st.write("Please provide your health details below to get a prediction on your lung cancer risk.") 

# Sidebar for input descriptions
st.sidebar.title("📝 Input Descriptions")
st.sidebar.write("""
- **Pregnancies:** Number of times pregnant.  
- **Glucose Level:** Higher glucose levels indicate higher risk.  
- **Blood Pressure:** Diastolic blood pressure (mm Hg).  
- **Skin Thickness:** Triceps skinfold thickness (mm).  
- **Insulin Level:** 2-hour serum insulin (mu U/ml).  
- **BMI:** Body mass index, weight in kg/(height in m)^2.  
- **Diabetes Pedigree Function:** Likelihood of diabetes based on family history.  
- **Age:** Age in years.  
""")

# Collect user inputs
with st.container(border=True):
    pregnancies = st.number_input("Number of Pregnancies:", min_value=0, max_value=20, value=0)
    glucose = st.slider("Glucose Level (mg/dL):", 50, 200, 100)
    blood_pressure = st.slider("Blood Pressure (mm Hg):", 40, 140, 80)
    skin_thickness = st.slider("Skin Thickness (mm):", 0, 100, 20)
    insulin = st.slider("Insulin Level (mu U/ml):", 0, 500, 50)
    bmi = st.slider("Body Mass Index (BMI):", 10.0, 50.0, 25.0, step=0.1)
    dpf = st.slider("Diabetes Pedigree Function:", 0.0, 2.5, 0.5, step=0.01)
    age = st.number_input("Age (years):", min_value=10, max_value=100, value=25)


# Prepare input data for prediction
input_data = pd.DataFrame({
    "Pregnancies": [pregnancies],
    "Glucose": [glucose],
    "BloodPressure": [blood_pressure],
    "SkinThickness": [skin_thickness],
    "Insulin": [insulin],
    "BMI": [bmi],
    "DiabetesPedigreeFunction": [dpf],
    "Age": [age]
})

# Prediction button
if st.button("🧮 Predict", help="Click to analyze your diabetes risk."):
    prediction = model.predict(input_data)

    st.subheader("Prediction Result:")
    if prediction[0] == 1:
        st.error("⚠️ The model predicts that you are at risk of diabetes. Please consult a healthcare professional.")
    else:
        st.success("✅ The model predicts that you are not at risk of diabetes.")
