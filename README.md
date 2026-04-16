# AI Incident Management System (ServiceNow-Inspired)

## 🚀 Overview
This project is an AI-powered incident management system inspired by ServiceNow. It predicts ticket priority and automatically assigns incidents to appropriate support teams.

## 🧠 Features
- Predicts incident priority using Machine Learning
- Uses NLP (TF-IDF) to understand ticket descriptions
- Automatically assigns tickets (L1 / L2 support)
- Simple interactive UI using Streamlit

## 🛠️ Tech Stack
- Python
- Scikit-learn
- Pandas
- Streamlit
- NLP (TF-IDF)

## 📊 Example
Input: "Server is down in US region"  
Output:
- Priority: High  
- Assigned Team: L2 Support

## ▶️ How to Run
```bash
pip install -r requirements.txt
cd app
streamlit run app.py