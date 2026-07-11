import streamlit as st
import sqlite3

DATABASE = "database/smartstudy.db"

st.set_page_config(
    page_title="Progress Tracker",
    page_icon="📈",
    layout="wide"
)

st.title("📈 Progress Tracker")

user_id = st.session_state.get("user_id", 1)

connection = sqlite3.connect(DATABASE)
cursor = connection.cursor()

# Count Subjects
cursor.execute(
    "SELECT COUNT(*) FROM subjects WHERE user_id=?",
    (user_id,)
)

subject_count = cursor.fetchone()[0]

connection.close()

study_hours = 12
quiz_score = 80
completed_topics = 6

col1, col2 = st.columns(2)

with col1:
    st.metric("📚 Subjects", subject_count)
    st.metric("⏰ Study Hours", study_hours)

with col2:
    st.metric("📝 Quiz Average", f"{quiz_score}%")
    st.metric("✅ Completed Topics", completed_topics)

st.write("---")

st.subheader("Overall Progress")

overall = int((quiz_score + completed_topics * 10) / 2)

if overall > 100:
    overall = 100

st.progress(overall / 100)

st.success(f"Overall Progress : {overall}%")