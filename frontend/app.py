# import streamlit as st
#
# st.set_page_config(page_title="IASW System", layout="wide")
#
# st.title("🏦 Intelligent Account Servicing Workflow (IASW)")
#
# st.markdown("""
# Welcome to IASW System
#
# ### Features:
#
# * 📄 Submit Account Change Requests
# * 🤖 AI-based Document Verification
# * 👨‍⚖️ Human Checker Approval
#   """)
#
# st.info("Use the sidebar to navigate between Intake Form and Checker Review")

import streamlit as st

st.set_page_config(page_title="IASW System", layout="wide")

# ---- HEADER ----
st.markdown(
    """
    <h1 style='text-align: center; color: #1f4e79;'>
        🏦 Intelligent Account Servicing Workflow
    </h1>
    <h4 style='text-align: center; color: gray;'>
        AI-powered automation for secure account changes
    </h4>
    <hr>
    """,
    unsafe_allow_html=True
)

# ---- HERO SECTION ----
col1, col2 = st.columns([2, 1])

with col1:
    st.markdown("### 🚀 What this system does")
    st.markdown(
        """
        IASW helps banks automate and validate account servicing requests using AI and human verification.

        - 📄 Submit name change requests  
        - 🤖 AI verifies documents & extracts data  
        - 📊 Confidence scoring & fraud detection  
        - 👨‍⚖️ Final approval by checker  
        """
    )

with col2:
    st.info("💡 Use the sidebar to navigate")

# ---- FEATURES SECTION ----
st.markdown("## ✨ Key Features")

c1, c2, c3 = st.columns(3)

with c1:
    st.markdown("### 📄 Intake")
    st.write("Submit customer requests with supporting documents")

with c2:
    st.markdown("### 🤖 AI Engine")
    st.write("OCR + LLM + validation + confidence scoring")

with c3:
    st.markdown("### 👨‍⚖️ Checker")
    st.write("Human-in-the-loop approval system")

# ---- WORKFLOW SECTION ----
st.markdown("## 🔄 Workflow")

st.code(
    "User → Upload → AI Processing → Confidence Check → Human Approval → System Update",
    language="text"
)

# ---- STATUS SECTION ----
st.markdown("## 📊 System Status")

colA, colB, colC = st.columns(3)

with colA:
    st.success("Backend Running ✅")

with colB:
    st.success("AI Workflow Active 🤖")

with colC:
    st.success("Database Connected 💾")

# ---- FOOTER ----
st.markdown("---")

st.markdown(
    "<center><small>IASW Project • FastAPI + LangGraph + Streamlit</small></center>",
    unsafe_allow_html=True
)