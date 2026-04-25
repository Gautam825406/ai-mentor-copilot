import streamlit as st
import pandas as pd
import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
model = genai.GenerativeModel("gemini-2.5-flash")

st.title("AI Mentor Copilot")

df = pd.read_csv("student_data.csv")

def calculate_risk(row):
    risk = 0

    if row["score"] < 50:
        risk += 1
    if row["accuracy"] < 60:
        risk += 1
    if row["attendance"] < 70:
        risk += 1

    if risk >= 2:
        return "High Risk"
    elif risk == 1:
        return "Medium Risk"
    else:
        return "Low Risk"

df["risk"] = df.apply(calculate_risk, axis=1)

student_name = st.selectbox("Select Student", df["name"].unique())
student = df[df["name"] == student_name].iloc[0]

st.write("### Student Data")
st.write(student)

if st.button("Generate Insight"):
    prompt = f"""
    Analyze student performance and give:
    - Summary
    - Weak areas
    - Risk level
    - Mentor actions

    Student:
    Name: {student['name']}
    Subject: {student['subject']}
    Topic: {student['topic']}
    Score: {student['score']}
    Accuracy: {student['accuracy']}
    Attendance: {student['attendance']}
    Risk: {student['risk']}

    Answer in simple Hinglish.
    """

    response = model.generate_content(prompt)
    st.write(response.text)

st.write("## Ask Doubt")

doubt = st.text_area("Enter doubt")

if st.button("Answer Doubt"):
    doubt_prompt = f"""
    Student: {student['name']}
    Subject: {student['subject']}
    Topic: {student['topic']}
    Risk Level: {student['risk']}

    Doubt: {doubt}

    Explain in simple Hinglish and suggest one practice task.
    """

    response = model.generate_content(doubt_prompt)
    st.write(response.text)