import streamlit as st

st.set_page_config(
    page_title="Settings",
    page_icon="⚙️",
    layout="wide"
)

st.title("⚙️ Settings")

theme = st.selectbox(
    "Theme",
    [
        "Light",
        "Dark"
    ]
)

engine = st.selectbox(
    "AI Engine",
    [
        "Gemini AI",
        "LM Studio"
    ]
)

st.write("---")

st.write("Profile")

st.write("Name :", st.session_state.get("name", "Student"))
st.write("Education :", st.session_state.get("education", "B.Tech"))

if st.button("Save Settings"):
    st.success("Settings Saved Successfully")