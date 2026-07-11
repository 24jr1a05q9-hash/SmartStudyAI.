import streamlit as st
import sqlite3

DATABASE = "database/smartstudy.db"

st.set_page_config(
    page_title="Dashboard",
    page_icon="🏠",
    layout="wide"
)

# ---------------- USER DETAILS ----------------

name = st.session_state.get("name", "Student")
education = st.session_state.get("education", "Not Available")
user_id = st.session_state.get("user_id", 1)

# ---------------- SUBJECT COUNT ----------------

connection = sqlite3.connect(DATABASE)
cursor = connection.cursor()

cursor.execute(
    "SELECT COUNT(*) FROM subjects WHERE user_id=?",
    (user_id,)
)

subject_count = cursor.fetchone()[0]

connection.close()

# ---------------- DASHBOARD ----------------

st.title("🏠 SmartStudyAI Dashboard")

st.success(f"Welcome, {name}")

st.write(f"🎓 Education : **{education}**")

st.markdown("---")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("📚 Subjects", subject_count)

with col2:
    st.metric("⏰ Study Hours", "0")

with col3:
    st.metric("📝 Quiz Score", "0%")

st.markdown("---")

st.subheader("📌 Quick Access")

st.page_link(
    "pages/Subjects.py",
    label="📚 My Subjects",
    icon="📚"
)

st.page_link(
    "pages/Study_Planner.py",
    label="📅 Study Planner",
    icon="📅"
)

st.page_link(
    "pages/Quiz.py",
    label="❓ Quiz",
    icon="❓"
)

st.page_link(
    "pages/Progress_Tracker.py",
    label="📈 Progress Tracker",
    icon="📈"
)

st.page_link(
    "pages/Settings.py",
    label="⚙️ Settings",
    icon="⚙️"
)

st.page_link(
    "pages/AI_Workspace.py",
    label="🤖 AI Workspace",
    icon="🤖"
)

st.markdown("---")

st.info("SmartStudyAI helps students manage subjects, study plans, quizzes, and AI-powered learning in one platform.")