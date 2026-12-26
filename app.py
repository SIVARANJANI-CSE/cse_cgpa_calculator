import streamlit as st

st.set_page_config(
    page_title="PSNACET R2022 CSE CGPA Calculator",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded",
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

TOTAL_CURRICULUM_CREDITS = sum(cr for courses in CURRICULUM.values() for _, _, cr in courses)

st.markdown(
    """
    <style>
        .block-container { padding-top: 1.5rem; padding-bottom: 2.5rem; max-width: 1120px; }
        .hero-card {
            background: linear-gradient(135deg, #0f172a 0%, #1e3a8a 55%, #0ea5e9 100%);
            padding: 24px 28px;
            border-radius: 18px;
            color: #ffffff;
            margin-bottom: 18px;
            box-shadow: 0 10px 25px rgba(15, 23, 42, 0.16);
        }
        .hero-badge {
            display: inline-block;
            background: rgba(255, 255, 255, 0.16);
            border: 1px solid rgba(255, 255, 255, 0.25);
            padding: 4px 12px;
            border-radius: 999px;
            font-size: 12px;
            font-weight: 600;
            margin-bottom: 10px;
        }
        .hero-title { font-size: 30px; font-weight: 800; margin: 0 0 6px 0; line-height: 1.2; }
        .hero-sub { font-size: 14px; opacity: 0.92; margin: 0; }
        .kpi-card {
            background: #ffffff;
            border: 1px solid #e2e8f0;
            border-radius: 14px;
            padding: 16px 18px;
            box-shadow: 0 2px 10px rgba(15, 23, 42, 0.04);
        }
        .kpi-label { font-size: 12px; color: #64748b; font-weight: 700; text-transform: uppercase; letter-spacing: 0.04em; }
        .kpi-val { font-size: 28px; font-weight: 800; color: #0f172a; margin-top: 4px; }
        .kpi-note { font-size: 12px; color: #475569; margin-top: 2px; }
        .sem-banner {
            background: #f8fafc;
            border-left: 4px solid #2563eb;
            padding: 10px 14px;
            border-radius: 8px;
            margin-bottom: 10px;
            font-size: 14px;
        }
    </style>
    """,
    unsafe_allow_html=True,
)


def reset_all_grades():
    for sem_name, courses in CURRICULUM.items():
        for code, _, _ in courses:
            st.session_state[f"full_{sem_name}_{code}"] = "Skip"
            st.session_state[f"single_{sem_name}_{code}"] = "Skip"


def compute_sem_stats(sem_name, prefix="full"):
    points = 0.0
    credits = 0.0
    completed = 0
    rows = []
    for code, title, credit in CURRICULUM[sem_name]:
        key = f"{prefix}_{sem_name}_{code}"
        grade = st.session_state.get(key, "Skip")
        gp = GRADE_POINTS[grade]
        if gp is not None:
            points += gp * credit
            credits += credit
            completed += 1
        rows.append(
            {
                "Code": code,
                "Course": title,
                "Credits": credit,
                "Grade": grade,
                "Points": "-" if gp is None else f"{gp * credit:g}",
            }
        )
    sgpa = (points / credits) if credits > 0 else None
    return sgpa, points, credits, completed, rows


with st.sidebar:
    st.markdown("### ⚙️ Controls & Scale")
    st.caption("10-Point Grading Reference")
    st.dataframe(
        [
            {"Grade": k, "Point": v}
            for k, v in GRADE_POINTS.items()
            if v is not None
        ],
        hide_index=True,
        use_container_width=True,
    )
    st.divider()
    st.button("🔄 Reset All Grades", on_click=reset_all_grades, use_container_width=True)
    st.info("Non-credit / Induction / NCC courses are excluded from GPA calculation.")

st.markdown(
    f"""
    <div class="hero-card">
        <div class="hero-badge">PSNACET • B.E. CSE (R2022)</div>
        <div class="hero-title">🎓 CGPA & SGPA Calculator</div>
        <div class="hero-sub">Includes GE3152 (Heritage of Tamils) &amp; GE3252 (Tamils and Technology) • Total Curriculum: {TOTAL_CURRICULUM_CREDITS:g} Credits</div>
    </div>
    """,
    unsafe_allow_html=True,
)

mode = st.radio(
    "Calculation Mode",
    ["Full (Sem 1–8)", "Single Sem", "Prev + Curr"],
    horizontal=True,
    label_visibility="collapsed",
)

if mode == "Full (Sem 1–8)":
    overall_points = 0.0
    overall_credits = 0.0
    overall_completed = 0
    total_courses = sum(len(v) for v in CURRICULUM.values())
    sem_summaries = []
    all_rows = []

    for sem_name, courses in CURRICULUM.items():
        with st.expander(sem_name, expanded=(sem_name in ["Semester I", "Semester II", "Semester III", "Semester IV"])):
            cols = st.columns(2)
            for idx, (code, title, credit) in enumerate(courses):
                key = f"full_{sem_name}_{code}"
                if key not in st.session_state:
                    st.session_state[key] = "Skip"
                with cols[idx % 2]:
                    st.selectbox(
                        f"**{code}** — {title} ({credit:g} cr)",
                        list(GRADE_POINTS.keys()),
                        key=key,
                    )
            sgpa, pts, cr, done, rows = compute_sem_stats(sem_name, prefix="full")
            overall_points += pts
            overall_credits += cr
            overall_completed += done
            sgpa_text = f"{sgpa:.2f}" if sgpa is not None else "—"
            st.markdown(
                f'<div class="sem-banner"><b>{sem_name} SGPA:</b> {sgpa_text} &nbsp;|&nbsp; <b>Credits Counted:</b> {cr:g} &nbsp;|&nbsp; <b>Courses:</b> {done}/{len(courses)}</div>',
                unsafe_allow_html=True,
            )
            sem_summaries.append(
                {
                    "Semester": sem_name,
                    "SGPA": sgpa_text,
                    "Credits": f"{cr:g}",
                    "Completed": f"{done}/{len(courses)}",
                }
            )
            for r in rows:
                if r["Grade"] != "Skip":
                    all_rows.append({"Semester": sem_name, **r})

    cgpa = (overall_points / overall_credits) if overall_credits > 0 else 0.0
    pct_approx = cgpa * 10.0 if overall_credits > 0 else 0.0

    k1, k2, k3, k4 = st.columns(4)
    k1.markdown(
        f'<div class="kpi-card"><div class="kpi-label">Current CGPA</div><div class="kpi-val">{cgpa:.2f}</div><div class="kpi-note">out of 10.00</div></div>',
        unsafe_allow_html=True,
    )
    k2.markdown(
        f'<div class="kpi-card"><div class="kpi-label">Credits Counted</div><div class="kpi-val">{overall_credits:g}</div><div class="kpi-note">of {TOTAL_CURRICULUM_CREDITS:g} total</div></div>',
        unsafe_allow_html=True,
    )
    k3.markdown(
        f'<div class="kpi-card"><div class="kpi-label">Courses Entered</div><div class="kpi-val">{overall_completed}</div><div class="kpi-note">of {total_courses} courses</div></div>',
        unsafe_allow_html=True,
    )
    k4.markdown(
        f'<div class="kpi-card"><div class="kpi-label">Indicative %</div><div class="kpi-val">{pct_approx:.1f}%</div><div class="kpi-note">CGPA × 10 (check univ rule)</div></div>',
        unsafe_allow_html=True,
    )

    st.progress(min(overall_credits / TOTAL_CURRICULUM_CREDITS, 1.0))

    st.markdown("### 📊 Semester Summary")
    st.dataframe(sem_summaries, hide_index=True, use_container_width=True)

    if all_rows:
        summary_lines = [
            "PSNACET B.E. CSE (R2022) - CGPA Summary",
            f"Current CGPA: {cgpa:.2f} / 10.00 (Credits: {overall_credits:g})",
            "",
        ] + [f"{s['Semester']}: SGPA {s['SGPA']} ({s['Credits']} cr)" for s in sem_summaries]
        st.download_button(
            "⬇️ Download Summary (.txt)",
            data="\n".join(summary_lines),
            file_name="psnacet_cse_cgpa_summary.txt",
            mime="text/plain",
        )

elif mode == "Single Sem":
    sem_name = st.selectbox("Select Semester", list(CURRICULUM.keys()))
    courses = CURRICULUM[sem_name]
    cols = st.columns(2)
    for idx, (code, title, credit) in enumerate(courses):
        key = f"single_{sem_name}_{code}"
        if key not in st.session_state:
            st.session_state[key] = "Skip"
        with cols[idx % 2]:
            st.selectbox(
                f"**{code}** — {title} ({credit:g} cr)",
                list(GRADE_POINTS.keys()),
                key=key,
            )

    sgpa, pts, cr, done, rows = compute_sem_stats(sem_name, prefix="single")
    c1, c2, c3 = st.columns(3)
    c1.metric(f"{sem_name} SGPA", f"{sgpa:.2f}" if sgpa is not None else "—")
    c2.metric("Credits Counted", f"{cr:g}")
    c3.metric("Courses Entered", f"{done}/{len(courses)}")
    st.dataframe(rows, hide_index=True, use_container_width=True)

else:
    st.markdown("### 🧮 Previous CGPA + Current Semester")
    col1, col2 = st.columns(2)
    prev_cgpa = col1.number_input("Previous CGPA", min_value=0.0, max_value=10.0, value=0.0, step=0.01)
    prev_credits = col2.number_input("Previous Total Credits", min_value=0.0, max_value=200.0, value=0.0, step=0.5)

    col3, col4 = st.columns(2)
    curr_sgpa = col3.number_input("Current Sem SGPA", min_value=0.0, max_value=10.0, value=0.0, step=0.01)
    curr_credits = col4.number_input("Current Sem Credits", min_value=0.0, max_value=50.0, value=0.0, step=0.5)

    denom = prev_credits + curr_credits
    if denom > 0:
        new_cgpa = ((prev_cgpa * prev_credits) + (curr_sgpa * curr_credits)) / denom
        st.success(f"Updated CGPA: **{new_cgpa:.2f} / 10.00**  •  Total Credits: **{denom:g}**")
    else:
        st.info("Enter credits above to calculate the updated CGPA.")
