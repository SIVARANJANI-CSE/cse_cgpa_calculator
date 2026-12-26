import streamlit as st

st.set_page_config(
    page_title="PSNACET R2022 CSE CGPA Calculator",
    page_icon="🎓",
    layout="centered",
)

GRADE_POINTS = {
    "Skip": None,
    "O": 10,
    "A+": 9,
    "A": 8,
    "B+": 7,
    "B": 6,
    "C": 5,
    "U/RA": 0,
}

CURRICULUM = {
    "Semester I": [
        ("HS2121", "Professional English and Functional Skills", 4),
        ("MA2122", "Calculus for Engineers", 4),
        ("PH2123", "Engineering Physics", 3),
        ("CY2124", "Engineering Chemistry", 3),
        ("GE2125", "Problem Solving and Python Programming", 3),
        ("GE3152", "Heritage of Tamils", 1),
        ("GE2181", "Problem Solving and Python Programming Lab", 2),
        ("BS2182", "Physics and Chemistry Lab", 2),
    ],
    "Semester II": [
        ("HS2221", "Communicative English", 2),
        ("MA2224", "Probability, Statistics and Linear Algebra", 4),
        ("PH2221", "Quantum Physics", 3),
        ("GE2221", "Engineering Graphics", 4),
        ("EE2225", "Basic Electrical and Electronics Engineering", 3),
        ("CS2221", "Programming in C", 3),
        ("GE3252", "Tamils and Technology", 1),
        ("GE2281", "Engineering Practices Lab", 2),
        ("CS2281", "Programming in C Lab", 1.5),
        ("HS2281", "Communication and Soft Skills Lab", 1.5),
    ],
    "Semester III": [
        ("MA2C21", "Discrete Mathematics", 4),
        ("EC2C22", "Digital Principles and Computer Organization", 4),
        ("CS2321", "Software Engineering", 3),
        ("CS2312", "Data Structures", 3),
        ("CS2323", "Object Oriented Programming", 3),
        ("CS2381", "Data Structures Using C++ Lab", 1.5),
        ("CS2382", "OOP Lab", 1.5),
        ("GE2381", "Professional Development", 1),
    ],
    "Semester IV": [
        ("CS2411", "Theory of Computation", 3),
        ("CS2C12", "Database Management Systems", 3),
        ("CS2413", "Computer Networks", 3),
        ("CS2414", "Design and Analysis of Algorithm", 3),
        ("IT2C25", "Introduction to Operating Systems", 3),
        ("GE2421", "Environmental Sciences and Sustainability", 2),
        ("CS2481", "DBMS Lab", 1.5),
        ("CS2482", "Operating Systems Lab", 1.5),
        ("CS2483", "Networks Lab", 1.5),
    ],
    "Semester V": [
        ("CS2C11", "Artificial Intelligence and Machine Learning", 3),
        ("CS2512", "Compiler Design", 4),
        ("CS2513", "Object Oriented Analysis and Design", 4),
        ("CS2C14", "Foundations of Data Science", 3),
        ("PEC1", "Professional Elective I", 3),
        ("PEC2", "Professional Elective II", 3),
        ("CS2581", "AI & ML Lab", 1.5),
        ("CS2582", "Data Science Lab", 1.5),
    ],
    "Semester VI": [
        ("CS2611", "Cryptography and Cyber Security", 4),
        ("CS2612", "Internet of Things", 4),
        ("OEC1", "Open Elective I", 3),
        ("OEC2", "Open Elective II", 3),
        ("OEC3", "Open Elective III", 3),
        ("PEC3", "Professional Elective III", 3),
        ("PEC4", "Professional Elective IV", 3),
        ("CS2698", "Mini Project", 1.5),
    ],
    "Semester VII": [
        ("GE2721", "Human Values and Ethics", 2),
        ("MGT", "Management Elective", 3),
        ("PEC5", "Professional Elective V", 3),
        ("PEC6", "Professional Elective VI", 3),
        ("OEC4", "Open Elective IV", 3),
        ("CS2791", "Summer Internship", 2),
    ],
    "Semester VIII": [
        ("CS2891", "Project Work / Internship", 10),
    ],
}

st.title("🎓 PSNACET — B.E. CSE (R2022) CGPA Calculator")
st.caption("10-Point Grading Scale • Non-credit courses excluded from GPA")

mode = st.radio(
    "Mode select பண்ணுங்க",
    ["Full (Sem 1–8)", "Single Sem", "Prev + Curr"],
    horizontal=True,
)

if mode == "Full (Sem 1–8)":
    total_points = 0.0
    total_credits = 0.0

    for sem_name, courses in CURRICULUM.items():
        with st.expander(sem_name, expanded=(sem_name in ["Semester I", "Semester II", "Semester III", "Semester IV"])):
            sem_points = 0.0
            sem_credits = 0.0
            for code, title, credit in courses:
                grade = st.selectbox(
                    f"{code} — {title} ({credit} cr)",
                    list(GRADE_POINTS.keys()),
                    key=f"{sem_name}_{code}",
                )
                gp = GRADE_POINTS[grade]
                if gp is not None:
                    sem_points += gp * credit
                    sem_credits += credit
            if sem_credits > 0:
                st.info(f"**{sem_name} SGPA:** {sem_points / sem_credits:.2f}  |  Credits: {sem_credits:g}")
            total_points += sem_points
            total_credits += sem_credits

    if total_credits > 0:
        st.success(f"### Overall CGPA: {total_points / total_credits:.2f} / 10.0  (Credits: {total_credits:g})")
    else:
        st.warning("குறைந்தது ஒரு சப்ஜெக்ட்டுக்காவது Grade செலக்ட் பண்ணுங்க.")

elif mode == "Single Sem":
    sem_name = st.selectbox("Semester", list(CURRICULUM.keys()))
    sem_points = 0.0
    sem_credits = 0.0
    for code, title, credit in CURRICULUM[sem_name]:
        grade = st.selectbox(
            f"{code} — {title} ({credit} cr)",
            list(GRADE_POINTS.keys()),
            key=f"single_{sem_name}_{code}",
        )
        gp = GRADE_POINTS[grade]
        if gp is not None:
            sem_points += gp * credit
            sem_credits += credit

    if sem_credits > 0:
        st.success(f"### {sem_name} SGPA: {sem_points / sem_credits:.2f} / 10.0  (Credits: {sem_credits:g})")

else:
    col1, col2 = st.columns(2)
    prev_cgpa = col1.number_input("Previous CGPA", min_value=0.0, max_value=10.0, value=0.0, step=0.01)
    prev_credits = col2.number_input("Previous Total Credits", min_value=0.0, value=0.0, step=0.5)

    col3, col4 = st.columns(2)
    curr_sgpa = col3.number_input("Current Sem SGPA", min_value=0.0, max_value=10.0, value=0.0, step=0.01)
    curr_credits = col4.number_input("Current Sem Credits", min_value=0.0, value=0.0, step=0.5)

    denom = prev_credits + curr_credits
    if denom > 0:
        new_cgpa = ((prev_cgpa * prev_credits) + (curr_sgpa * curr_credits)) / denom
        st.success(f"### Updated CGPA: {new_cgpa:.2f} / 10.0  (Total Credits: {denom:g})")