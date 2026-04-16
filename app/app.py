import streamlit as st
import joblib

model = joblib.load('../models/model.pkl')
vectorizer = joblib.load('../models/vectorizer.pkl')

st.title("AI Incident Management System")

# NEW: text input
description = st.text_area("Enter Incident Description")

if st.button("Predict & Assign"):
    X = vectorizer.transform([description])
    pred = model.predict(X)[0]

    priority_map = {0: "high", 1: "low", 2: "medium"}
    predicted_priority = priority_map[pred]

    # Auto assignment
    if predicted_priority == "high":
        team = "L2 Support Team"
    elif predicted_priority == "medium":
        team = "L1 Support Team"
    else:
        team = "Self-Service Queue"

    st.success(f"Predicted Priority: {predicted_priority}")
    st.info(f"Assigned To: {team}")