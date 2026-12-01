import streamlit as st
import google.generativeai as genai
from dotenv import load_dotenv
import os
import time

# Load environment variables
load_dotenv()

# Initialize Google AI model
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))
model = genai.GenerativeModel("gemini-1.5-flash")

# Function to stream the response
def stream_response(response_text):
    placeholder = st.empty()
    streamed_text = ""
    for word in response_text.split():
        streamed_text += f"{word} "
        placeholder.markdown(f"<p class='bot-reply'>{streamed_text}</p>", unsafe_allow_html=True)
        time.sleep(0.01)  # Simulate typing delay

# Function to analyze symptoms
def analyze_symptoms(symptoms, duration, severity, medications, additional_info):
    """
    Analyze symptoms and provide possible conditions, precautions, and remedies.
    """
    try:
        # Construct the query with additional details
        prompt = f""" You are a medical Ai Expert. Analyze the following symptoms and additional information.
        I have the following symptoms: {symptoms}.
        Duration: {duration}
        Severity: {severity}
        Medications taken: {medications}
        Additional Information: {additional_info}
        Instructions:
        1. Condition 1: [Description]
        2. Condition 2: [Description]
        3. Precautions: [Precaution 1, Precaution 2, ...]
        4. Suggest all the medicine related to the found disease.
        5. Remedies: [Remedy 1, Remedy 2, ...]
        6. Include if immediate medical attention is required.
        7. Include a disclaimer: "Consult a qualified healthcare professional for a conclusive diagnosis."
        
    
        """
        # AI Response
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"Error: {e}"

# Function to fetch tips from API
def fetch_tips(category):
    """
    Fetch health tips from API based on selected category.
    """
    try:
        prompt = f"Provide health tips related to {category}. Include practical suggestions and recommendations."
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"Error: {e}"

# Streamlit Web App UI
st.warning('⚠️Note: This symptom checker AI is powered by AI from PreMedix. Please use the results responsibly and seek professional medical advice if needed.')

# Sidebar Navigation
page = st.sidebar.radio("Select a page", ["Symptom Checker AI", "Health Tips"])

if page == "Symptom Checker AI":
    st.header('🤒 Symptom Checker AI', anchor='symptom-checker', divider='rainbow')
    with st.expander('What is Symptom Checker AI?'):
        st.write('The symptom checker AI is a Google AI based tool or system that helps users assess potential health conditions based on the symptoms they provide. It works by analyzing user-submitted symptoms, such as headaches, fever, or cough, and offering possible diagnoses, recommendations, or general health advice. The goal is to give users an understanding of what might be causing their symptoms and guide them on whether they should seek further medical attention.')

    st.write("Describe your symptoms, and I'll provide possible conditions and advice.") 
    with st.container(border=True):
        symptoms = st.text_area("📝 Describe your symptoms:", placeholder="E.g., headache, cough, fever")
        duration = st.selectbox("⏳ How long have you had these symptoms?", ["Less than a day", "1-3 days", "4-7 days", "More than a week"])
        severity = st.selectbox("⚠️ How severe are your symptoms?", ["Mild", "Moderate", "Severe"])
        medications = st.text_input("💊 Are you taking any medications?", placeholder="E.g., Paracetamol, Ibuprofen")
        additional_info = st.text_area("📝 Additional information (optional):", placeholder="E.g., recent travel, allergies, etc.")
  
    # Analyze Button
    if st.button("🔍 Analyze Symptoms"):
      with st.spinner("⏳ Analyzing symptoms... Please wait."):
            # Analyze Symptoms
             result = analyze_symptoms(symptoms, duration, severity, medications, additional_info)
             st.subheader("📋 Analysis Result:")
             st.write(result)  # Stream the result
    else:
      st.warning("⚠️ Please describe your symptoms.")

elif page == "Health Tips":
    # Health Tips Page
    st.header("💡 Health Tips Generator",divider="rainbow")
    tips_category = st.selectbox("📚 Category", ["General Health", "Diet", "Exercise", "Mental Health"])

    # Fetch Tips Button
    fetch_tips_button = st.button("💬 Get Tips")
    st.sidebar.markdown("<h2>📖 FAQs</h2>", unsafe_allow_html=True)
    st.sidebar.markdown("""
    <h4>1️⃣ What health categories do you provide tips on?</h4>
    <ul>
      <li> We provide health tips in the following categories: General Health, Diet, Exercise, and Mental Health.</li>
    </ul>
    <h4>2️⃣ Are the health tips personalized?</h4>
    <ul>
      <li> The health tips provided are general in nature. They are not personalized to your specific health condition. It’s always recommended to seek advice from a healthcare professional for personalized recommendations.</li>
    </ul>
    <h4>3️⃣ How can I get the most relevant health tips?</h4>
    <ul>
      <li> Select the category that best matches your current health needs. This will ensure the tips provided are more aligned with your situation.</li>
    </ul>
""", unsafe_allow_html=True)
    
    # Check if the button was clicked
    if fetch_tips_button:
        with st.spinner("⏳ Fetching tips... Please wait."):
            tips = fetch_tips(tips_category)
            stream_response(tips)  # Stream the tips response
    elif not fetch_tips_button:
        # Empty space for tips if not fetched yet
        pass


# FAQ Section
st.markdown("<br><br>", unsafe_allow_html=True)
with st.container(border=True):
    st.header("🔧 AI FAQs")  
    faqs_system = {  
        "What is Symptom Checker AI?":  
        "Symptom Checker AI analyzes the symptoms you provide and suggests possible conditions. It helps users understand potential health concerns but does not replace professional medical consultation.",  

        "How accurate is the AI's analysis?":  
        "The AI offers possible conditions based on the symptoms entered, but accuracy depends on the quality of the input. Always consult a healthcare professional for an accurate diagnosis.",  

        "What types of symptoms can be analyzed?":  
        "The AI can analyze a wide range of symptoms, including fever, headaches, pain, fatigue, and skin conditions. However, for emergencies, seek immediate medical attention.",  

        "Can the AI recommend treatments or medications?":  
        "No, the AI does not prescribe treatments or medications. It only provides possible conditions and suggests seeking medical advice from a professional.",  

        "What details can improve the analysis?":  
        "Providing details like age, gender, duration of symptoms, and any prior medical history can enhance the AI's analysis quality."  
    }  

    for question, answer in faqs_system.items():  
        with st.expander(f"**🔍 {question}**"):  
            st.write(answer)  

