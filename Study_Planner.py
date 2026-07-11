import streamlit as st
import sqlite3
from datetime import date

DATABASE = "database/smartstudy.db"

st.set_page_config(
    page_title="Study Planner",
    page_icon="📅",
    layout="wide"
)

st.title("📅 AI Study Planner")

user_id = st.session_state.get("user_id", 1)

study_hours = st.number_input(
    "Daily Study Hours",
    min_value=1,
    max_value=12,
    value=4
)

exam_date = st.date_input(
    "Exam Date",
    min_value=date.today()
)

connection = sqlite3.connect(DATABASE)
cursor = connection.cursor()

cursor.execute(
    "SELECT subject_name FROM subjects WHERE user_id=?",
    (user_id,)
)

subjects = cursor.fetchall()

connection.close()

subject_list = [item[0] for item in subjects]

st.write("### Subjects")

for subject in subject_list:
    st.write("📘", subject)

if st.button("Generate Study Plan"):

    st.success("Study Plan Generated")

    time = 9

    for subject in subject_list:

        st.write(
            f"🕘 {time}:00 - {time+1}:00  →  {subject}"
        )

        time += 1

    st.write("📖 Revision : Last 1 Hour")