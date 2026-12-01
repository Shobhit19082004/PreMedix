import streamlit as st
import firebase_admin
from firebase_admin import credentials, firestore

# Firebase Initialization (Make sure firebase_key.json is in your project folder)
if not firebase_admin._apps:
    cred = credentials.Certificate("premedix-1f77e-firebase-adminsdk-fbsvc-26cbf3831f.json")
    firebase_admin.initialize_app(cred)
db = firestore.client()

st.title("💬 Patient Feedback Form")
st.write("We value your feedback to improve our healthcare services!")

# Create the Feedback Form
with st.form(key="feedback_form"):
    name = st.text_input("👤 Name", placeholder="Enter your full name", help="Your name will help us personalize your experience.")
    email = st.text_input("📧 Email", placeholder="Enter your email address", help="This will help us get back to you if needed.")
    age = st.number_input("🎂 Age", min_value=1, max_value=120, help="Enter your age.")
    rating = st.slider("🌟 How would you rate your experience?", 1, 5, step=1)
    feedback = st.text_area("📝 Feedback", placeholder="Write your feedback here...", help="Share your thoughts or suggestions.")
    
    # Submit Button
    submit_button = st.form_submit_button("Submit Feedback")

# Handle Form Submission
if submit_button:
    if name and email and feedback:
        # Store feedback in Firestore
        db.collection("feedback").add({
            "name": name,
            "email": email,
            "age": age,
            "rating": rating,
            "feedback": feedback
        })
        st.success("Thank you for your valuable feedback! 🩺")
    else:
        st.error("Please fill in all the required fields before submitting.")

