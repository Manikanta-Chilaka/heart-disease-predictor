import streamlit as st
import pickle
import numpy as np

# Load the saved model
model = pickle.load(open("heart_disease_classification.pkl", "rb"))

st.title("Heart Disease Predictor")
st.write("Fill in the details below:")

# Input fields (based on your dataset features)
age = st.number_input("Age", min_value=1, max_value=120, value=50)
sex = st.selectbox("Sex", options=[0, 1], format_func=lambda x: "Female" if x == 0 else "Male")
cp = st.selectbox("Chest Pain Type (0-3)", options=[0, 1, 2, 3])
trestbps = st.number_input("Resting Blood Pressure", value=120)
chol = st.number_input("Cholesterol", value=200)
fbs = st.selectbox("Fasting Blood Sugar > 120mg/dl", options=[0, 1], format_func=lambda x: "No" if x == 0 else "Yes")
restecg = st.selectbox("Resting ECG (0-2)", options=[0, 1, 2])
thalach = st.number_input("Max Heart Rate Achieved", value=150)
exang = st.selectbox("Exercise Induced Angina", options=[0, 1], format_func=lambda x: "No" if x == 0 else "Yes")
oldpeak = st.number_input("ST Depression (oldpeak)", value=0.0)
slope = st.selectbox("Slope of ST segment (0-2)", options=[0, 1, 2])
ca = st.selectbox("Number of Major Vessels (0-3)", options=[0, 1, 2, 3])
thal = st.selectbox("Thal (0-3)", options=[0, 1, 2, 3])

# Predict button
if st.button("Predict"):
    input_data = np.array([[age, sex, cp, trestbps, chol, fbs,
                            restecg, thalach, exang, oldpeak, slope, ca, thal]])
    prediction = model.predict(input_data)
    
    if prediction[0] == 1:
        st.error("⚠️ High risk of Heart Disease detected.")
    else:
        st.success("✅ No Heart Disease detected.")