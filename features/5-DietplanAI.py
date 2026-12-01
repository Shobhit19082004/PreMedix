import streamlit as st
import google.generativeai as genai
from dotenv import load_dotenv
import os
import time

# Load environment variables
load_dotenv()

# Configure Gemini API
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
genai.configure(api_key=GOOGLE_API_KEY)
gemini_model = genai.GenerativeModel("gemini-1.5-flash")

# Function to get diet plan
def generate_diet_plan(disease):
    """
    Generates a diet plan for a person based on the given health issue.
    """
    try:
        prompt = f"""
        I am a healthcare assistant bot. A person has the following condition: {disease}.
        Provide a one-day diet plan including breakfast, lunch, dinner, and snacks in a table format.
        Ensure the plan is nutritious and supports recovery from the condition.
        """
        response = gemini_model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"Error generating diet plan: {e}"


# Streamlit UI
st.warning('⚠️Note: This Diet Planner AI is powered by AI from PreMedix. The suggested diet plans are AI-generated and should not replace medical advice. Consult a dietitian or healthcare professional for personalized recommendations.')

st.header('🍽️ Diet Planner AI', anchor='diet-planner-ai', divider='rainbow')
with st.expander('What is Diet Planner AI?'):
    st.write('The Diet Planner AI is a Google AI based tool that generates personalized daily diet plans based on your health conditions, such as fever, dengue, COVID-19, and other diseases, offering tailored food and nutritional recommendations to support recovery and overall well-being. While the AI aims to provide helpful dietary suggestions, it is not a substitute for professional medical or nutritional advice; always consult a healthcare provider for an accurate treatment and diet plan.')
    # Symptom Details
st.write("Provide your health issues, and I'll provide you the diet plan for a day.") 

# User input
disease = st.text_input("🔍 Enter your health issue (e.g., fever, dengue, diabetes):", key="disease_input")

# Get Diet Plan
if st.button("Generate Diet Plan"):
    if disease.strip():
        st.write("⏳ Generating your personalized diet plan... Please wait.")
        diet_plan = generate_diet_plan(disease)
        st.subheader("🍴 Your Diet Plan for the Day:")
        st.write(diet_plan)
    else:
        st.warning("⚠️ Please enter a health issue to generate a diet plan.")

# FAQs Section
st.markdown("<br><br>", unsafe_allow_html=True)
with st.container(border=True):
    st.header("🔧 AI FAQs")  
    faqs_system = {  
        "What is the AI Diet Planner?":  
        "The AI Diet Planner is a smart tool that provides personalized meal plans based on your dietary preferences, health goals, and nutritional needs.",  

        "How does the AI create a personalized diet plan?":  
        "The AI analyzes your inputs such as age, weight, fitness goals, dietary restrictions, and health conditions to generate customized meal recommendations.",  

        "Can I specify allergies or dietary restrictions?":  
        "Yes, you can input any food allergies, intolerances, or dietary preferences (e.g., vegetarian, keto, gluten-free) to get a tailored meal plan.",  

        "Does the AI provide calorie and nutrient breakdowns?":  
        "Yes, each meal plan includes details on calories, macronutrients, and essential vitamins to help you maintain a balanced diet.",  

        "Can I modify or update my meal preferences?":  
        "Absolutely! You can update your preferences anytime, and the AI will adjust your meal plan accordingly."  
    }  

    for question, answer in faqs_system.items():  
        with st.expander(f"**🔍 {question}**"):  
            st.write(answer)  

