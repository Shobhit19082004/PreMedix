import streamlit as st
from streamlit_lottie import st_lottie
import requests
from PIL import Image
import json
from features.auth import authentication


# Function to Load Lottie Animations
def get(path: str):
    with open(path) as p:
        return json.load(p)

# CSS for font styles
st.markdown("""
    <style>
        /* Importing Google Fonts */
        @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;600&display=swap');
        
        body {
            font-family: 'Poppins', sans-serif;
            background-color: #f4f4f4;
        }

        h1, h2, h3 {
            font-family: 'Poppins', sans-serif;
        }

        h1 {
            font-size: 60px;
            color: #4A90E2;
            text-align: center;
            font-weight: 600;
        }

        h3 {
            font-size: 28px;
            color: #7F8C8D;
            text-align: center;
            font-weight: 400;
        }

        h2 {
            font-size: 32px;
            color: #27AE60;
            font-weight: 600;
        }

        p {
            font-size: 18px;
            line-height: 1.8;
            font-weight: 400;
        }

        ul {
            font-size: 18px;
            line-height: 2;
            font-weight: 400;
        }

        li {
            margin-bottom: 10px;
        }

        a {
            color: #3498DB;
        }

        .footer {
            text-align: center;
            font-size: 16px;
            color: #7F8C8D;
        }
    </style>
""", unsafe_allow_html=True)


# Banner Image 
image = Image.open('Animations/Banner1.jpg')  

import base64
from io import BytesIO

buffered = BytesIO()
image.save(buffered, format="PNG")
img_str = base64.b64encode(buffered.getvalue()).decode()

st.markdown(f"""
    <div style="display: flex; justify-content: center;">
        <img src="data:image/png;base64,{img_str}" style="width: 1500px; height: 600px; border-radius: 10px; box-shadow: 0 4px 8px rgba(59, 13, 175, 0.2);"/>
    </div>
""", unsafe_allow_html=True)

# PreMedix Title and Subtitle
st.markdown("""
<h1 style='text-align: center; font-size: 60px; color:#4A90E2; font-family: Arial Black;'> 🧑🏽‍⚕️PreMedix</h1>
<h3 style='text-align: center; font-size: 28px; color:#7F8C8D;'>Empowering Healthcare with AI: Precise Predictions, Better Lives
</h3>
<style>
#   h1 {
#     border-bottom: 4px solid;
#     border-image: linear-gradient(to right, #FF7F50, #FFD700, #32CD32, #1E90FF);
#     border-image-slice: 1;
  }
  h3 {
    border-bottom: 4px solid;
    border-image: linear-gradient(to right, #FF7F50, #FFD700, #32CD32, #1E90FF);
    border-image-slice: 1;
  }
</style>
""", unsafe_allow_html=True)


st.markdown("<br><br>", unsafe_allow_html=True)

# About PreMedix Section
with st.container(border=True):
    col1, col2 = st.columns(2)
    with col1:
        st.header("ℹ️ About PreMedix",divider="rainbow")
        st.markdown("""<p style='font-size: 20px; line-height: 1.8;'>
    <b>PreMedix</b> is a cutting-edge, AI-powered web application designed to <b>detect multiple diseases</b> with high accuracy.<br>
        <ul style='list-style-type: none; padding: 0;'>
        <li style='font-size: 18px; margin: 5px 0px; padding: 10px; border-radius: 5px;'>🌟 PreMedix is an AI-powered web application designed to predict multiple diseases quickly and accurately. Using advanced machine learning algorithms, it simplifies healthcare by providing fast, reliable, and secure predictions. With a user-friendly interface and smart analytics, PreMedix helps users make informed health decisions, enabling early diagnosis and better outcomes—all from the comfort of their devices.</li>
        <li style='font-size: 18px; margin: 5px 0; padding: 10px; border-radius: 5px;'>🌟 It uses advanced machine learning and deep learning algorithms to analyze user inputs and predict disease likelihood quickly and efficiently.</li>
        </ul>
    </p>
    """, unsafe_allow_html=True)
        with col2:
            st.markdown("<br><br>", unsafe_allow_html=True)
            path = get('Animations/Animation - 1736172441933.json')
            st_lottie(path, height=300)

st.markdown("<br><br>", unsafe_allow_html=True)

# Features Section
with st.container(border=True):
    col1, col2 = st.columns(2)
    with col2:
        st.header("✨ Key Features", divider="rainbow")
        st.markdown("""
    <ul style='font-size: 18px; line-height: 2; list-style-type: none; padding: 0;'>
    <li style='font-size: 18px; margin: 5px 0; padding: 10px; border-radius: 5px;'><b>🔍 Machine Learning Based Multi-Disease Detection:</b></li>
    </ul>
    <ul style='font-size: 18px; list-style-type: none; padding: 0;'>
    <li style='font-size: 18px'>🫁 Lung Cancer</li>
    <li style='font-size: 18px'>❤️ Heart Disease</li>
    <li style='font-size: 18px'>💉 Diabetes</li>
    <li style='font-size: 18px' >🧠 Brain Stroke</li>
    <li style='font-size: 18px' >👨‍🦯 Parkinson's Disease</li>
    </ul>
    <ul style='list-style-type: none; padding: 0;'>
    <li style='font-size: 18px; margin: 5px 0; padding: 10px; border-radius: 5px;'><b>🖥️ User-Friendly Interface:</b> Interactive and easy-to-use design.</li>
    <li style='font-size: 18px; margin: 5px 0; padding: 10px; border-radius: 5px;'><b>⚡ AI-Powered Accuracy:</b> Ensures high prediction performance.</li>
    <li style='font-size: 18px; margin: 5px 0; padding: 10px; border-radius: 5px;'><b>🔒 Secure and Private:</b> Data is processed securely without storage.</li>
    </ul>
    """, unsafe_allow_html=True)
        with col1:
            st.markdown("<br><br>", unsafe_allow_html=True)
            st.markdown("<br><br>", unsafe_allow_html=True)
            path = get('Animations/Animation - 1736184853531.json')
            st_lottie(path, height=400)

st.markdown("<br><br>", unsafe_allow_html=True)

# Benefits Section
with st.container(border=True):
    col3, col4 = st.columns(2)
    with col3:
        st.header("🌟 Why Choose PreMedix?",divider="rainbow")
        st.markdown("""
    <ul style='font-size: 18px; line-height: 2;list-style-type: none'>
    <li style='font-size: 18px; margin: 5px 0; padding: 10px; border-radius: 5px;'><b>⏳ Early Detection Saves Lives:</b> Timely predictions can lead to faster treatments and better outcomes.</li>
    <li style='font-size: 18px; margin: 5px 0; padding: 10px; border-radius: 5px;'><b>📱 Accessible Anywhere:</b> Available on any device with an internet connection.</li>
    <li style='font-size: 18px; margin: 5px 0; padding: 10px; border-radius: 5px;'><b>👌 Easy to Use:</b> No technical knowledge required—just input data and get results!</li>
    </ul>
    """, unsafe_allow_html=True)
        with col4:
            path = get('Animations/Animation - 1736172774697 (1).json')
            st_lottie(path, height=300)

st.markdown("<br><br>", unsafe_allow_html=True)

# faq section 
with st.container(border=True):
    st.header("🔧 AI FAQs")  
    faqs_system = {  
    "What is the primary purpose of this AI-based health app?":  
    "This app is designed to provide users with AI-powered health support, including symptom analysis, mental health advice, diet recommendations, and personalized health tracking to improve overall well-being.",  

    "Is this app a substitute for professional medical consultation?":  
    "No, this app provides health-related insights and suggestions based on AI analysis, but it does not replace professional medical advice, diagnosis, or treatment.",  

    "Do I need to create an account to use the app?":  
    "Yes, users need to register and log in to access the app's features. This helps maintain personalized recommendations and ensures data privacy.",  

    "Is this app suitable for all age groups?":  
    "Yes, the app provides health recommendations and insights that are generally applicable. However, for children or elderly individuals with specific medical conditions, professional medical advice is recommended.",  

    "How can I give feedback or report an issue?":  
    "You can share feedback or report any issues through the app's feedback section, which helps us improve user experience and address any technical concerns.",  

    "Does this app require internet access?":  
    "Yes, a stable internet connection is required to access all features, as the app relies on AI algorithms and online data processing for generating recommendations and analysis.",  

    "Can I delete my account and data?":  
    "Yes, you have full control over your account. You can request data deletion through the settings or contact support for further assistance."  
}  
    for question, answer in faqs_system.items():  
        with st.expander(f"**🔍 {question}**"):  
            st.write(answer)  
st.markdown("<br><br>", unsafe_allow_html=True)

# Contact Section
st.markdown("""
<h2 style='color:#3498DB; font-size: 32px;'>📞 Contact Us</h2>
<p style='font-size: 18px;'>
- <b>Email:</b> support@premedix.com<br>
- <b>Phone:</b> +91 123-456-7890<br>
- <b>Website:</b> <a href='http://www.premedix.com' style='color:#E74C3C;'>www.premedix.com</a>
</p>
""", unsafe_allow_html=True)

st.markdown("<br><br>", unsafe_allow_html=True)

st.markdown("""
<h2 style='color:#F39C12; font-size: 32px;'>📢 Stay Connected!</h2>
<p style='font-size: 18px;'>
Follow us on 
<a href='https://www.linkedin.com' style='color:#3498DB;'>LinkedIn</a> | 
<a href='https://www.twitter.com' style='color:#3498DB;'>Twitter</a> | 
<a href='https://www.instagram.com' style='color:#3498DB;'>Instagram</a>
</p>
""", unsafe_allow_html=True)

# Footer
st.markdown("<hr>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; font-size: 16px; color:#7F8C8D;'>© 2025 PreMedix. All Rights Reserved.</p>", unsafe_allow_html=True)