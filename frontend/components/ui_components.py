import streamlit as st

def render_header(title):
    st.title(title)
    st.divider()

def render_request_details(req):
    st.write("### 🧾 Request Details")
    st.write("Customer ID:", req["customer_id"])
    st.write("Old Name:", req["old_name"])
    st.write("New Name:", req["new_name"])

def render_confidence(scores):
    st.write("### 📊 Confidence Scores")
    for key, value in scores.items():
        st.write(f"{key}: {value}%")
