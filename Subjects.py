import streamlit as st
import sqlite3

DATABASE = "database/smartstudy.db"

st.set_page_config(
    page_title="Subjects",
    page_icon="📚",
    layout="wide"
)

st.title("📚 My Subjects")

user_id = st.session_state.get("user_id", 1)

# ---------------- Add Subject ----------------

subject = st.text_input("Enter Subject Name")

if st.button("Add Subject"):

    if subject.strip():

        connection = sqlite3.connect(DATABASE)
        cursor = connection.cursor()

        cursor.execute(
            "INSERT INTO subjects(user_id, subject_name) VALUES(?, ?)",
            (user_id, subject)
        )

        connection.commit()
        connection.close()

        st.success("Subject Added Successfully")

        st.rerun()

# ---------------- Show Subjects ----------------

st.markdown("---")

connection = sqlite3.connect(DATABASE)
cursor = connection.cursor()

cursor.execute(
    "SELECT id, subject_name FROM subjects WHERE user_id=?",
    (user_id,)
)

subjects = cursor.fetchall()

connection.close()

if subjects:

    st.subheader("My Subjects")

    for subject_id, subject_name in subjects:

        col1, col2 = st.columns([5,1])

        with col1:
            st.write("📘", subject_name)

        with col2:

            if st.button("Delete", key=subject_id):

                connection = sqlite3.connect(DATABASE)
                cursor = connection.cursor()

                cursor.execute(
                    "DELETE FROM subjects WHERE id=?",
                    (subject_id,)
                )

                connection.commit()
                connection.close()

                st.rerun()

else:

    st.info("No Subjects Added")