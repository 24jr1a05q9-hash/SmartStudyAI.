import streamlit as st

st.set_page_config(
    page_title="Quiz",
    page_icon="❓",
    layout="wide"
)

st.title("❓ Quiz Generator")

subject = st.selectbox(
    "Select Subject",
    [
        "DBMS",
        "Java",
        "Python",
        "Operating System",
        "Statistics"
    ]
)

st.write("---")

score = 0

# Question 1
q1 = st.radio(
    "1. What does CPU stand for?",
    [
        "Central Process Unit",
        "Central Processing Unit",
        "Computer Personal Unit",
        "Control Process Unit"
    ]
)

# Question 2
q2 = st.radio(
    "2. Which language is used for AI?",
    [
        "Python",
        "HTML",
        "CSS",
        "XML"
    ]
)

# Question 3
q3 = st.radio(
    "3. DBMS stands for?",
    [
        "Database Management System",
        "Data Base Machine System",
        "Digital Base Management",
        "None"
    ]
)

# Question 4
q4 = st.radio(
    "4. RAM is?",
    [
        "Permanent Memory",
        "Temporary Memory",
        "Hard Disk",
        "CPU"
    ]
)

# Question 5
q5 = st.radio(
    "5. Python is?",
    [
        "Programming Language",
        "Database",
        "Operating System",
        "Compiler"
    ]
)

if st.button("Submit Quiz"):

    score = 0

    if q1 == "Central Processing Unit":
        score += 1

    if q2 == "Python":
        score += 1

    if q3 == "Database Management System":
        score += 1

    if q4 == "Temporary Memory":
        score += 1

    if q5 == "Programming Language":
        score += 1

    st.success(f"Your Score : {score} / 5")

    percentage = (score / 5) * 100

    st.progress(int(percentage))

    st.write(f"Percentage : {percentage}%")