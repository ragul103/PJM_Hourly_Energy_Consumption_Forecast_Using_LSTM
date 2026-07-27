import streamlit as st
import pickle
import os
import numpy as np
import pandas as pd

import plotly.express as px
import plotly.graph_objects as go
import matplotlib.pyplot as plt

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="Diabetic Retinopathy Prediction",
    page_icon="👁️",
    layout="centered"
)
st.success("""
### Welcome!

Enter the patient's health details and click **Predict**
to estimate the probability of diabetic retinopathy.

The application provides:
- ✅ Prediction Result
- 📊 Confidence Score
- 📈 Health Parameter Visualization
- 🎯 Risk Probability Gauge
- 🥧 Risk Distribution Chart
- 💡 Health Recommendations
""")

# -----------------------------
# Load Model
# -----------------------------
@st.cache_resource
def load_files():
    model = pickle.load(open("retinopathy_model.pkl", "rb"))
    scaler = pickle.load(open("scaler.pkl", "rb"))
    return model, scaler

model, scaler = load_files()

# -----------------------------
# Header
# -----------------------------
st.title("👁️ Diabetic Retinopathy Prediction")

st.write(
    "Predict the likelihood of diabetic retinopathy using a trained Logistic Regression model."
)

st.divider()

# -----------------------------
# Patient Information
# -----------------------------
st.subheader("Patient Information")

col1, col2 = st.columns(2)

with col1:
    age = st.number_input(
        "Age",
        min_value=1,
        max_value=120,
        value=35
    )

    systolic_bp = st.number_input(
        "Systolic Blood Pressure",
        min_value=50,
        max_value=250,
        value=120
    )

with col2:
    diastolic_bp = st.number_input(
        "Diastolic Blood Pressure",
        min_value=30,
        max_value=180,
        value=80
    )

    cholesterol = st.number_input(
        "Cholesterol",
        min_value=50,
        max_value=500,
        value=180
    )

st.divider()

# -----------------------------
#PREDICTION
# -----------------------------
if st.button("Predict", use_container_width=True):

    patient = np.array([[age, systolic_bp, diastolic_bp, cholesterol]])
    patient_scaled = scaler.transform(patient)

    prediction = model.predict(patient_scaled)[0]
    probability = model.predict_proba(patient_scaled)[0][1]

    # Prediction Result
    st.subheader("Prediction Result")

    if prediction == 1:
        st.error("🔴 High Risk of Diabetic Retinopathy")
    else:
        st.success("🟢 Low Risk of Diabetic Retinopathy")

    st.metric("Prediction Confidence", f"{probability*100:.2f}%")

    st.progress(probability)

    # -----------------------------
    # -----------------------------
# Visual Analytics
# -----------------------------
st.divider()
st.subheader("📊 Visual Analytics")

# -----------------------------
# Horizontal Bar Chart
# -----------------------------
patient_df = pd.DataFrame({
    "Feature": ["Age", "Systolic BP", "Diastolic BP", "Cholesterol"],
    "Value": [age, systolic_bp, diastolic_bp, cholesterol]
})

fig_bar = px.bar(
    patient_df,
    x="Value",
    y="Feature",
    orientation="h",
    color="Feature",
    text="Value",
    title="Patient Health Parameters"
)

fig_bar.update_layout(
    height=420,
    showlegend=False,
    xaxis_title="Value",
    yaxis_title="",
    font=dict(size=14)
)

st.plotly_chart(fig_bar, use_container_width=True)

# -----------------------------
# Gauge & Pie Chart
# -----------------------------
col1, col2 = st.columns(2)

# Gauge Chart
with col1:

    fig_gauge = go.Figure(go.Indicator(
        mode="gauge+number",
        value=probability * 100,
        title={"text": "Risk Probability (%)"},
        gauge={
            "axis": {"range": [0, 100]},
            "bar": {"color": "darkblue"},
            "steps": [
                {"range": [0, 40], "color": "lightgreen"},
                {"range": [40, 70], "color": "yellow"},
                {"range": [70, 100], "color": "red"}
            ]
        }
    ))

    fig_gauge.update_layout(height=380)

    st.plotly_chart(fig_gauge, use_container_width=True)

# Pie Chart
with col2:

    pie_df = pd.DataFrame({
        "Category": ["Risk", "Safe"],
        "Value": [probability * 100, 100 - probability * 100]
    })

    fig_pie = px.pie(
        pie_df,
        values="Value",
        names="Category",
        title="Risk Distribution",
        hole=0.35
    )

    fig_pie.update_layout(height=380)

    st.plotly_chart(fig_pie, use_container_width=True)
#---------------        

    
st.sidebar.header("🧠 Model Information")

st.sidebar.info("""
This application predicts the risk of **Diabetic Retinopathy**
using a trained **Logistic Regression** machine learning model.
""")

st.sidebar.subheader("📌 Model Details")

st.sidebar.write("**Algorithm:** Logistic Regression")
st.sidebar.write("**Accuracy:** 77.08%")
st.sidebar.write("**ROC-AUC Score:** 84.07%")

st.sidebar.subheader("🩺 Input Features")

st.sidebar.markdown("""
- 👤 Age
- ❤️ Systolic Blood Pressure
- 💓 Diastolic Blood Pressure
- 🧪 Cholesterol
""")

st.sidebar.subheader("⚠️ Disclaimer")

st.sidebar.warning("""
This prediction is generated by a machine learning model and is intended for educational purposes only. It should not replace professional medical advice or diagnosis.
""")

st.sidebar.subheader("🛠️ Technologies Used")

st.sidebar.markdown("""
- Python
- Streamlit
- Scikit-learn
- NumPy
- Pandas
- Plotly
""")

st.divider()

st.markdown("""
### 👁️ About This Application

This application uses a **Machine Learning** model to estimate the
risk of diabetic retinopathy based on patient health parameters.
It provides an easy-to-use interface for demonstrating predictive
analytics in healthcare.

**Note:** The prediction is for educational and research purposes only
and should always be confirmed by a qualified healthcare professional.
""")

st.divider()

st.caption("© 2026 Diabetic Retinopathy Prediction System | Built with ❤️ using Streamlit")
