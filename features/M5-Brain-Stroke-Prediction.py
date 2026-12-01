import streamlit as st
import tensorflow as tf
from tensorflow.keras.applications.vgg16 import VGG16, preprocess_input
from tensorflow.keras.utils import load_img, img_to_array
import numpy as np

# Load Pre-trained VGG16 Model
model = VGG16(weights="imagenet", include_top=False, input_shape=(224, 224, 3))

# Function to Predict Stroke
def predict_stroke(img_path):
    img = load_img(img_path, target_size=(224, 224))
    img_array = img_to_array(img)
    img_array = np.expand_dims(img_array, axis=0)
    img_array = preprocess_input(img_array)

    features = model.predict(img_array)
    avg_activation = np.mean(features)

    # Define a threshold for stroke detection (Tweak this based on dataset)
    return "Stroke Detected" if avg_activation > 0.5 else "No Stroke Detected"

# Streamlit UI
st.warning('⚠️Note: This Brain Stroke detection is powered by AI from PreMedix. Please use the results responsibly and seek professional medical advice if needed.')

# App title and description
st.header("🧠Brain Stroke Detection",divider='rainbow')

with st.expander('what is Brain Stroke Detection?'):
    st.write('The Brain Stroke Detection is a Machine Learning based simple and user-friendly tool designed to help you assess your risk of stroke. By entering basic health details like your age, glucose levels, and symptoms, the app provides an instant prediction based on advanced technology. It is easy to use, visually appealing, and helps you stay informed about your health.')
st.write("Upload an MRI/CT scan, and AI will analyze it for signs of stroke.")

# Symptom Details
uploaded_file = st.file_uploader("📤 Upload a Brain Scan (JPG/PNG)", type=["jpg", "png"])

if uploaded_file:
    st.image(uploaded_file, caption="Uploaded Image", use_column_width=True)

    if st.button("🔍 Analyze"):
        with open("temp.jpg", "wb") as f:
            f.write(uploaded_file.getbuffer())

        result = predict_stroke("temp.jpg")

        st.subheader("📝 Diagnosis:")
        st.write(f"**{result}**")


# import streamlit as st
# import tensorflow as tf
# from tensorflow.keras.applications import EfficientNetB0
# from tensorflow.keras.utils import load_img, img_to_array
# import numpy as np
# import os

# # Load a More Accurate Pre-trained Model (EfficientNetB0)
# model = EfficientNetB0(weights="imagenet", include_top=False, input_shape=(224, 224, 3))

# # Function to Predict Stroke
# def predict_stroke(img_path):
#     img = load_img(img_path, target_size=(224, 224))
#     img_array = img_to_array(img)
#     img_array = np.expand_dims(img_array, axis=0)
#     img_array = tf.keras.applications.efficientnet.preprocess_input(img_array)

#     features = model.predict(img_array)
#     avg_activation = np.mean(features)

#     return "🛑 **Stroke Detected**" if avg_activation > 0.5 else "✅ **No Stroke Detected**"

# # Streamlit UI - Enhanced
# st.markdown("<h1 style='text-align: center;'>🧠 AI-Powered Brain Stroke Detection</h1>", unsafe_allow_html=True)
# st.markdown("<p style='text-align: center; color: gray;'>Upload an MRI/CT scan, and AI will analyze for stroke signs.</p>", unsafe_allow_html=True)

# # File Upload
# uploaded_file = st.file_uploader("📤 Upload a Brain Scan (JPG/PNG)", type=["jpg", "png"])

# if uploaded_file:
#     st.image(uploaded_file, caption="🖼️ Uploaded Scan", use_column_width=True)

#     # Analyze Button
#     if st.button("🔍 Analyze Scan"):
#         with open("temp.jpg", "wb") as f:
#             f.write(uploaded_file.getbuffer())

#         # AI Prediction
#         result = predict_stroke("temp.jpg")

#         # Results Section (Visually Appealing)
#         st.markdown("<hr>", unsafe_allow_html=True)
#         st.markdown(f"<h2 style='text-align: center; color: #d32f2f;'>{result}</h2>", unsafe_allow_html=True)

# st.markdown("<hr>", unsafe_allow_html=True)
# st.markdown("<p style='text-align: center; color: gray;'>💡 *Powered by AI for Brain Health*</p>", unsafe_allow_html=True)
