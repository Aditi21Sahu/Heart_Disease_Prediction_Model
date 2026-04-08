import streamlit as st
import pickle
import numpy as np

# Load trained model
model = pickle.load(open('heart_model.pkl', 'rb'))

# Title
st.title("❤️ Heart Disease Prediction App")

st.write("Enter the patient details below:")

# Input fields (Common 13-feature heart dataset)

age = st.number_input("Age", min_value=1, max_value=120)

sex = st.selectbox("Sex", [0, 1])
# 0 = Female, 1 = Male

cp = st.selectbox("Chest Pain Type (cp)", [0, 1, 2, 3])

trestbps = st.number_input("Resting Blood Pressure")

chol = st.number_input("Cholesterol")

fbs = st.selectbox("Fasting Blood Sugar > 120 mg/dl", [0, 1])

restecg = st.selectbox("Rest ECG", [0, 1, 2])

thalach = st.number_input("Maximum Heart Rate Achieved")

exang = st.selectbox("Exercise Induced Angina", [0, 1])

oldpeak = st.number_input("ST Depression (oldpeak)")

slope = st.selectbox("Slope of ST Segment", [0, 1, 2])

ca = st.selectbox("Number of Major Vessels (ca)", [0, 1, 2, 3])

thal = st.selectbox("Thal", [0, 1, 2, 3])

# Prediction button
if st.button("Predict"):

    input_data = np.array([
        age, sex, cp, trestbps, chol,
        fbs, restecg, thalach,
        exang, oldpeak, slope,
        ca, thal
    ]).reshape(1, -1)

    prediction = model.predict(input_data)

    if prediction[0] == 1:
        st.error("⚠️ Heart Disease Detected")
    else:
        st.success("✅ No Heart Disease Detected")