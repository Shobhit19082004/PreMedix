# import streamlit as st
# import firebase_admin
# from firebase_admin import credentials, firestore
# import pandas as pd
# import plotly.express as px
# import plotly.graph_objects as go

# # Custom CSS for a cleaner UI
# st.markdown(
#     """
#     <style>
#     .sidebar .sidebar-content {background-color: #f0f2f6;}
#     </style>
#     """,
#     unsafe_allow_html=True
# )

# # Initialize Firebase 
# if not firebase_admin._apps:
#     cred = credentials.Certificate("your-firebase-credentials.json")
#     firebase_admin.initialize_app(cred)

# db = firestore.client()

# # 🏆 Dashboard Header
# st.header("📊 User Health Dashboard",divider='rainbow')
# st.subheader("View your health records and analysis")

# # 📌 User Input for Data Retrieval
# st.sidebar.header("🔍 Search Records")
# user_name = st.sidebar.text_input("Enter Your Name:")

# if st.sidebar.button("Fetch Data"):
#     if user_name:
#         user_ref = db.collection("user_predictions").where("name", "==", user_name)
#         docs = user_ref.stream()

#         data = [doc.to_dict() for doc in docs]

#         if data:
#             df = pd.DataFrame(data)

#             # 🎯 Display User's Selected Models
#             st.subheader("📌 Selected Models and Results")
#             st.write("Here are your test results based on selected models:")
#             st.dataframe(df[["selected_model", "has_disease", "severity"]])

#             # 🔥 Disease Occurrence Pie Chart
#             col1, col2 = st.columns(2)
#             with col1:
#                 st.subheader("🩺 Disease Occurrence")
#                 disease_counts = df["has_disease"].value_counts().reset_index()
#                 disease_counts.columns = ["Disease Status", "Count"]

#                 fig1 = px.pie(
#                     disease_counts,
#                     names="Disease Status",
#                     values="Count",
#                     title="Disease Occurrence Distribution",
#                     color_discrete_sequence=["#FF6F61", "#6EC6CA"],
#                 )
#                 st.plotly_chart(fig1, use_container_width=True)

#             # 📊 Severity Level Analysis
#             with col2:
#                 st.subheader("📈 Severity Level Analysis")
#                 severity_counts = df["severity"].value_counts().reset_index()
#                 severity_counts.columns = ["Severity Level", "Count"]

#                 fig2 = px.bar(
#                     severity_counts,
#                     x="Severity Level",
#                     y="Count",
#                     title="Severity Level Distribution",
#                     color="Severity Level",
#                     color_discrete_sequence=px.colors.qualitative.Plotly,
#                 )
#                 st.plotly_chart(fig2, use_container_width=True)

#             # 📌 Model Selection Trend
#             st.subheader("📊 Model Selection Trend")
#             model_counts = df["selected_model"].value_counts().reset_index()
#             model_counts.columns = ["Model Name", "Count"]

#             fig3 = go.Figure(
#                 go.Bar(
#                     x=model_counts["Model Name"],
#                     y=model_counts["Count"],
#                     marker=dict(color=px.colors.qualitative.Vivid),
#                     text=model_counts["Count"],
#                     textposition="outside",
#                 )
#             )
#             fig3.update_layout(
#                 title="Model Usage Distribution",
#                 xaxis_title="Model Name",
#                 yaxis_title="Selection Count",
#                 plot_bgcolor="rgba(0,0,0,0)",
#                 paper_bgcolor="rgba(0,0,0,0)",
#             )
#             st.plotly_chart(fig3, use_container_width=True)

#         else:
#             st.warning("⚠ No records found for the entered name.")
#     else:
#         st.error("❗ Please enter your name.")
import streamlit as st
import firebase_admin
from firebase_admin import credentials, firestore
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# 🌐 Firebase Init
if not firebase_admin._apps:
    cred = credentials.Certificate("features/.streamlit/premedix-1f77e-firebase-adminsdk-fbsvc-26cbf3831f.json")  # Replace with actual path
    firebase_admin.initialize_app(cred)
db = firestore.client()

# 🎯 Streamlit UI Setup

st.markdown("<h2 style='text-align: center;'>📊 PreMedix - Personal Health Dashboard</h2>", unsafe_allow_html=True)
st.markdown("<h5 style='text-align: center;'>Track your disease predictions and severity levels</h5>", unsafe_allow_html=True)
st.divider()

# ✏️ Name input on main page
user_name = st.text_input("🔍 Enter Your Name to View Your Health Stats:")

if st.button("Fetch My Records"):
    if user_name:
        user_ref = db.collection("user_predictions").where("name", "==", user_name)
        docs = user_ref.stream()
        data = [doc.to_dict() for doc in docs]

        if data:
            df = pd.DataFrame(data)

            st.success(f"✅ {len(df)} record(s) found for '{user_name}'")

            # 📋 Summary Table
            st.markdown("### 🔎 Summary of Your Predictions")
            st.dataframe(df, use_container_width=True)

            col1, col2 = st.columns(2)

            # 1️⃣ Disease Prediction Result Distribution
            with col1:
                st.markdown("#### 🩺 Disease Prediction Status")
                disease_counts = df["has_disease"].value_counts().reset_index()
                disease_counts.columns = ["Disease Status", "count"]

                pie = px.pie(
                    disease_counts,
                    names="Disease Status",
                    values="count",
                    color_discrete_sequence=px.colors.sequential.RdBu
                )
                st.plotly_chart(pie, use_container_width=True)

            # 2️⃣ Severity Level Distribution
            with col2:
                st.markdown("#### 🚨 Severity Level Overview")
                severity_counts = df["severity"].value_counts().reset_index()
                severity_counts.columns = ["Severity Level", "count"]

                bar = px.bar(
                    severity_counts,
                    x="Severity Level",
                    y="count",
                    color="Severity Level",
                    color_discrete_sequence=px.colors.qualitative.Pastel
                )
                st.plotly_chart(bar, use_container_width=True)

            # 3️⃣ Disease-wise Severity Map
            st.markdown("### 🧠 Disease-wise Severity Distribution")
            severity_map = df.groupby(["selected_model", "severity"]).size().reset_index(name="count")
            grouped = px.bar(
                severity_map,
                x="selected_model",
                y="count",
                color="severity",
                barmode="group",
                color_discrete_sequence=px.colors.qualitative.Vivid,
                labels={"selected_model": "Disease", "count": "No. of Predictions"}
            )
            st.plotly_chart(grouped, use_container_width=True)

            # 4️⃣ Most Frequently Predicted Diseases
            st.markdown("### 📈 Most Frequently Selected Models")
            freq_model = df["selected_model"].value_counts().reset_index()
            freq_model.columns = ["Disease", "count"]

            donut = px.pie(
                freq_model,
                names="Disease",
                values="count",
                hole=0.4,
                color_discrete_sequence=px.colors.qualitative.Set3
            )
            st.plotly_chart(donut, use_container_width=True)

            # 5️⃣ Severity Comparison (Stacked Bar)
            st.markdown("### 📊 Comparative Severity Stack")
            stacked = px.histogram(
                df,
                x="selected_model",
                color="severity",
                barmode="stack",
                color_discrete_sequence=px.colors.qualitative.T10
            )
            st.plotly_chart(stacked, use_container_width=True)

        else:
            st.warning("⚠️ No records found for the entered name.")
    else:
        st.error("🚫 Please enter your name.")

