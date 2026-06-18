import streamlit as st
import pickle
import numpy as np

# Load trained model
model = pickle.load(open("placement_model.pkl", "rb"))

st.set_page_config(
    page_title="Student Placement Prediction",
    page_icon="🎓"
)

st.title("🎓 Student Placement Prediction System")
st.write("Enter student details to predict placement status.")

# Dropdowns
gender = st.selectbox(
    "Gender",
    ["Female", "Male"]
)

degree = st.selectbox(
    "Degree",
    ["B.Sc", "B.Tech", "BCA", "MCA"]
)

branch = st.selectbox(
    "Branch",
    ["CSE", "Civil", "ECE", "IT", "ME"]
)

# Numeric Inputs
age = st.number_input("Age", 18, 30, 21)
cgpa = st.number_input("CGPA", 0.0, 10.0, 7.0)

internships = st.number_input("Internships", 0, 10, 1)
projects = st.number_input("Projects", 0, 20, 3)

coding_skills = st.slider("Coding Skills", 1, 10, 5)
communication_skills = st.slider("Communication Skills", 1, 10, 5)

aptitude_score = st.number_input(
    "Aptitude Test Score",
    0,
    100,
    70
)

soft_skills = st.slider(
    "Soft Skills Rating",
    1,
    10,
    5
)

certifications = st.number_input(
    "Certifications",
    0,
    20,
    1
)

backlogs = st.number_input(
    "Backlogs",
    0,
    10,
    0
)

# Encoding
gender_map = {
    "Female": 0,
    "Male": 1
}

degree_map = {
    "B.Sc": 0,
    "B.Tech": 1,
    "BCA": 2,
    "MCA": 3
}

branch_map = {
    "CSE": 0,
    "Civil": 1,
    "ECE": 2,
    "IT": 3,
    "ME": 4
}

if st.button("Predict Placement"):

    features = np.array([[
        age,
        gender_map[gender],
        degree_map[degree],
        branch_map[branch],
        cgpa,
        internships,
        projects,
        coding_skills,
        communication_skills,
        aptitude_score,
        soft_skills,
        certifications,
        backlogs
    ]])

    prediction = model.predict(features)

    if prediction[0] == 1:
        st.success("🎉 Likely to be Placed")
    else:
        st.error("❌ Not Likely to be Placed")