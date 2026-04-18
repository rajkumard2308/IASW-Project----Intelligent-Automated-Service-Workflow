# import streamlit as st
# from components.api_client import get_pending_requests, approve_request, reject_request
# from components.ui_components import render_header
#
# render_header("👨‍⚖️ Checker Dashboard")
#
# requests = get_pending_requests()
#
# if not requests:
#     st.info("No pending requests")
#
# for req in requests:
#     st.subheader(f"📌 Request ID: {req['id']}")
#
#
#     # Basic details
#     st.write("👤 Customer ID:", req["customer_id"])
#     st.write("Old Name:", req["old_name"])
#     st.write("New Name:", req["new_name"])
#
#     st.write("### 🤖 AI Extraction")
#     st.write("Extracted Old Name:", req["extracted_old_name"])
#     st.write("Extracted New Name:", req["extracted_new_name"])
#
#     st.write("### 📊 Confidence Scores")
#     st.write("Old Name Confidence:", req["confidence_old_name"])
#     st.write("New Name Confidence:", req["confidence_new_name"])
#     st.write("Overall Confidence:", req["overall_confidence"])
#
#     st.write("Status:", req["status"])
#
#     if req["status"] == "AI_VERIFIED_PENDING_HUMAN":
#
#         comments = st.text_input(f"Comments for Request {req['id']}")
#
#         col1, col2 = st.columns(2)
#
#         with col1:
#             if st.button(f"Approve {req['id']}"):
#                 response = approve_request(req["id"], comments)
#                 st.success(response.get("message", "Approved"))
#
#         with col2:
#             if st.button(f"Reject {req['id']}"):
#                 if not comments:
#                     st.error("Comments required")
#                 else:
#                     response = reject_request(req["id"], comments)
#                     st.error(response.get("message", "Rejected"))
#
#     else:
#         st.info(f"Already {req['status']}")
#

import streamlit as st
from components.api_client import get_pending_requests, approve_request, reject_request
from components.ui_components import render_header

st.set_page_config(layout="wide")

# ---- HEADER ----
render_header("👨‍⚖️ Checker Dashboard")

requests = get_pending_requests()

if not requests:
    st.info("No pending requests")

for req in requests:
    with st.container():
        st.markdown(
            """
            <div style='background-color:#f9fafc; padding:20px; border-radius:12px;
            box-shadow:0px 3px 10px rgba(0,0,0,0.08); margin-bottom:20px;'>
            """,
            unsafe_allow_html=True
        )

        # ---- TITLE ----
        st.markdown(f"### 📌 Request ID: {req['id']}")

        col1, col2 = st.columns(2)

        # ---- LEFT SIDE ----
        with col1:
            st.markdown("#### 👤 Customer Details")
            st.write("Customer ID:", req["customer_id"])
            st.write("Old Name:", req["old_name"])
            st.write("New Name:", req["new_name"])

        # ---- RIGHT SIDE ----
        with col2:
            st.markdown("#### 🤖 AI Extraction")
            st.write("Extracted Old Name:", req["extracted_old_name"])
            st.write("Extracted New Name:", req["extracted_new_name"])

        # ---- CONFIDENCE METRICS ----
        st.markdown("#### 📊 Confidence Scores")

        c1, c2, c3 = st.columns(3)

        with c1:
            st.metric("Old Name", f"{req['confidence_old_name']}%")

        with c2:
            st.metric("New Name", f"{req['confidence_new_name']}%")

        with c3:
            st.metric("Overall", f"{req['overall_confidence']}%")

        # ---- STATUS ----
        status = req["status"]

        if status == "APPROVED":
            st.success(f"Status: {status} ✅")
        elif status == "REJECTED":
            st.error(f"Status: {status} ❌")
        else:
            st.warning(f"Status: {status} ⏳")

        # ---- ACTIONS ----
        if status == "AI_VERIFIED_PENDING_HUMAN":

            comments = st.text_input(
                f"💬 Comments for Request {req['id']}",
                placeholder="Enter approval/rejection comments..."
            )

            colA, colB = st.columns(2)

            with colA:
                if st.button(f"✅ Approve {req['id']}", use_container_width=True):
                    response = approve_request(req["id"], comments)

                    if "error" in response:
                        st.error(response["error"])
                    else:
                        st.success(response.get("message", "Approved"))

            with colB:
                if st.button(f"❌ Reject {req['id']}", use_container_width=True):
                    if not comments:
                        st.error("Comments required ❗")
                    else:
                        response = reject_request(req["id"], comments)

                        if "error" in response:
                            st.error(response["error"])
                        else:
                            st.error(response.get("message", "Rejected"))

        else:
            st.info(f"Already {status}")

        st.markdown("</div>", unsafe_allow_html=True)