# import streamlit as st
# from components.api_client import submit_request
# from utils.helpers import validate_inputs
# from components.ui_components import render_header
#
# render_header("📄 Submit Name Change Request")
#
# customer_id = st.text_input("Customer ID", "C001")
# old_name = st.text_input("Old Name", "Priya Sharma")
# new_name = st.text_input("New Name", "Priya Mehta")
#
# file = st.file_uploader("Upload Document", type=["png", "jpg", "jpeg", "pdf"])
#
# if st.button("Submit Request"):
#     valid, msg = validate_inputs(customer_id, old_name, new_name)
#
#     if not valid:
#         st.error(msg)
#
#     elif file is None:
#         st.error("Please upload a document")
#
#     else:
#         with st.spinner("Processing..."):
#             response = submit_request(
#                 customer_id,
#                 old_name,
#                 new_name,
#                 file
#             )
#
#         if "error" in response:
#             st.error(response["error"])
#         else:
#             st.success("Request submitted successfully!")
#             st.json(response)

import streamlit as st
from components.api_client import submit_request
from utils.helpers import validate_inputs
from components.ui_components import render_header

st.set_page_config(layout="wide")

# ---- HEADER ----
render_header("📄 Submit Name Change Request")

# ---- FORM CARD ----
with st.container():
    st.markdown(
        """
        <div style='background-color:#f9fafc; padding:25px; border-radius:12px;
        box-shadow:0px 3px 10px rgba(0,0,0,0.08);'>
        """,
        unsafe_allow_html=True
    )

    col1, col2 = st.columns(2)

    with col1:
        customer_id = st.text_input("👤 Customer ID", placeholder="e.g. C001")
        old_name = st.text_input("📝 Old Name",  placeholder="e.g. Priya Sharma")

    with col2:
        new_name = st.text_input("✨ New Name", placeholder="e.g. Priya Mehta")
        file = st.file_uploader(
            "📎 Upload Document",
            type=["png", "jpg", "jpeg", "pdf"]
        )

    st.markdown("<br>", unsafe_allow_html=True)

    # ---- CENTERED BUTTON ----
    c1, c2, c3 = st.columns([1, 2, 1])
    with c2:
        submit = st.button("🚀 Submit Request", use_container_width=True)

    st.markdown("</div>", unsafe_allow_html=True)

# ---- HANDLE SUBMISSION ----
if submit:
    valid, msg = validate_inputs(customer_id, old_name, new_name)

    if not valid:
        st.error(msg)

    elif file is None:
        st.error("Please upload a document ❗")

    else:
        with st.spinner("🤖 Processing your request..."):
            response = submit_request(
                customer_id,
                old_name,
                new_name,
                file
            )

        if not response:
            st.error("No response from backend ❌")

        elif "error" in response:
            st.error(response["error"])

        else:
            st.success("✅ Request submitted successfully!")

            # ---- RESULT UI ----
            st.markdown("### 📊 AI Result")

            colA, colB, colC = st.columns(3)

            with colA:
                st.metric(
                    "Old Name Confidence",
                    f"{response.get('confidence_old_name', 0)}%"
                )

            with colB:
                st.metric(
                    "New Name Confidence",
                    f"{response.get('confidence_new_name', 0)}%"
                )

            with colC:
                st.metric(
                    "Overall Confidence",
                    f"{response.get('overall_confidence', 0)}%"
                )

            st.markdown("### 🔍 Extracted Data")
            st.write("Extracted Old Name:", response.get("extracted_old_name"))
            st.write("Extracted New Name:", response.get("extracted_new_name"))
            st.write("Status:", response.get("status"))

            with st.expander("View Full Response"):
                st.json(response)