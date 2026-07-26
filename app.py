import streamlit as st
import pandas as pd
import pickle

# ----------------------------
# Load Trained Pipeline
# ----------------------------
with open("models/salary_prediction_model.pkl", "rb") as file:
    model = pickle.load(file)

# ----------------------------
# Page Title
# ----------------------------
st.set_page_config(
    page_title="Employee Salary Predictor",
    page_icon="💼",
    layout="centered"
)

st.title("💼 Employee Salary Predictor")
st.write("Enter the employee details below and click **Predict Salary**.")

st.divider()

# ----------------------------
# User Inputs
# ----------------------------
age = st.number_input(
    "Age",
    min_value=18,
    max_value=70,
    value=25
)

gender = st.selectbox(
    "Gender",
    ["Male", "Female"]
)

education = st.selectbox(
    "Education",
    [
        "High School",
        "Diploma",
        "Bachelor",
        "Master",
        "PhD"
    ]
)

department = st.selectbox(
    "Department",
    [
        "IT",
        "HR",
        "Finance",
        "Sales",
        "Marketing"
    ]
)

experience = st.number_input(
    "Years of Experience",
    min_value=0,
    max_value=40,
    value=2
)

performance = st.slider(
    "Performance Score",
    1,
    10,
    7
)

projects = st.number_input(
    "Projects Completed",
    min_value=0,
    max_value=50,
    value=5
)

overtime = st.number_input(
    "Overtime Hours",
    min_value=0,
    max_value=100,
    value=10
)

city = st.selectbox(
    "City",
    [
        "Hyderabad",
        "Mumbai",
        "Delhi",
        "Bangalore",
        "Kolkata",
        "Chennai"
    ]
)

st.divider()

# ----------------------------
# Prediction
# ----------------------------
if st.button("Predict Salary"):

    new_employee = pd.DataFrame({
        "Age": [age],
        "Gender": [gender],
        "Education": [education],
        "Department": [department],
        "Experience": [experience],
        "PerformanceScore": [performance],
        "ProjectsCompleted": [projects],
        "OvertimeHours": [overtime],
        "City": [city]
    })

    prediction = model.predict(new_employee)

    st.success(f"💰 Predicted Salary: ₹{prediction[0]:,.2f}")