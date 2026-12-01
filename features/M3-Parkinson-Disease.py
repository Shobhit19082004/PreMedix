import streamlit as st
import google.generativeai as genai
import os
from dotenv import load_dotenv

# Load API Key
load_dotenv()
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

# Configure Gemini 1.5 Ultra (Fine-Tuned for Concise Medical Analysis)
genai.configure(api_key=GOOGLE_API_KEY)
model = genai.GenerativeModel(
    "gemini-1.5-pro",
    system_instruction="""
    You are an AI neurologist specializing in Parkinson’s Disease detection.
    Your task is to provide **short, to-the-point, and medically accurate** insights.
    
    Response format:
    1. **Parkinson’s Likelihood Score:** (0-100%)  
    2. **Top 3 Risk Factors** (briefly listed)  
    3. **Recommended Medical Tests** (only key tests)  
    4. **Next Steps:** What the user should do next (keep it short)  
    """,
    generation_config={"temperature": 0.2, "top_p": 0.85, "max_output_tokens": 512}  # Shorter, precise responses
)

# Streamlit UI
st.warning('⚠️Note: This Parkinson’s Disease AI Detector is powered by AI from PreMedix. Please use the results responsibly and seek professional medical advice if needed.')
st.header("🧠 Parkinson’s Disease AI Detector",divider='rainbow')
with st.expander('What is Parkinson’s Disease AI Detector ?'):
    st.write('The Parkinson’s Disease AI Detector is a Google AI based tool that analyzes and provides detailed insights, observations, recommendations, and treatment suggestions based on your symptoms. It aims to assist in understanding potential conditions but is not a replacement for professional medical diagnosis; always consult a healthcare professional for an accurate assessment and treatment plan."')

# Symptom Details
st.write("Please provide your health details below to get a prediction on your lung cancer risk.") 

# Sidebar for Symptom Tracking
st.sidebar.title("📊 Symptom Tracker")

# User Inputs
st.subheader("🔎 Provide Your Symptoms")
symptoms = st.text_area("📝 Describe symptoms (e.g., tremors, stiffness, slow movement):")
age = st.number_input("🎂 Enter your age:", min_value=1, max_value=120, step=1)
family_history = st.radio("👨‍👩‍👦‍👦 Family history of Parkinson’s?", ["Yes", "No"])
existing_conditions = st.text_input("🏥 Other neurological conditions? (Optional)")

# AI Analysis Button
if st.button("🔍 Analyze Symptoms"):


    # AI Prompt
    prompt = f"""
    Patient Details:
    - Age: {age}
    - Symptoms: {symptoms}
    - Family History: {family_history}
    - Other Conditions: {existing_conditions if existing_conditions else 'None'}

    Provide a **concise** response with:
    1. Parkinson’s likelihood (0-100%)
    2. Top 3 risk factors
    3. Recommended tests (only the most important)
    4. Next steps for the user
    """

    # AI Response
    with st.spinner("AI is generating the analysis..."):
        response = model.generate_content(prompt)

    st.subheader("📋 AI Analysis Result:")
    st.write(response.text)

    # Symptom Tracking Feature
    if st.sidebar.button("💾 Save Symptoms"):
        with open("symptom_history.txt", "a") as f:
            f.write(f"Age: {age}, Symptoms: {symptoms}, Family History: {family_history}, Conditions: {existing_conditions}\n")
        st.sidebar.success("✅ Symptoms saved for tracking!")

    # Show Symptom History
    if os.path.exists("symptom_history.txt"):
        st.sidebar.subheader("📈 Symptom History")
        with open("symptom_history.txt", "r") as f:
            history = f.readlines()
        for entry in history:
            st.sidebar.write(entry.strip())
