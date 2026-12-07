import streamlit as st

# Replace these values
STUDENT_NAME = "Hira Khurshid"
REGISTRATION_NUMBER = "FA23-BCS-038"

st.set_page_config(
    page_title="CSC418 Lab Assignment 02",
    page_icon="🚀",
    layout="wide"
)

st.markdown(
    f"""
    <div style="text-align:center; margin-top:100px;">
        <h1 style="font-size:70px; color:#1E88E5;">
            🚀 Deployed by
        </h1>
        <h1 style="font-size:90px; color:#43A047;">
            {STUDENT_NAME}
        </h1>
        <h2 style="font-size:50px; color:#FB8C00;">
            {REGISTRATION_NUMBER}
        </h2>
    </div>
    """,
    unsafe_allow_html=True
)
