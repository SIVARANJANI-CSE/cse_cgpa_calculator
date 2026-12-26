import streamlit as st

try:
    st._config.set_option("theme.base", "light")
    st._config.set_option("theme.primaryColor", "#0f6b5c")
    st._config.set_option("theme.backgroundColor", "#f5f6f8")
    st._config.set_option("theme.secondaryBackgroundColor", "#ffffff")
    st._config.set_option("theme.textColor", "#17202e")
except Exception:
    pass

st.set_page_config(
    page_title="PSNACET R2022 CSE CGPA Calculator",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded",
)

GRADE_POINTS = {
    "Skip": None, "O": 10, "A+": 9, "A": 8, "B+": 7, "B": 6, "C": 5, "U/RA": 0,
}
GRADE_OPTIONS = list(GRADE_POINTS)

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

SEMESTERS = list(CURRICULUM)
TOTAL_CREDITS = sum(cr for courses in CURRICULUM.values() for _, _, cr in courses)
TOTAL_COURSES = sum(len(v) for v in CURRICULUM.values())
MODES = ["Full (Sem 1–8)", "Single Sem", "Prev + Curr"]
PREFIXES = dict(zip(MODES, ["full", "single", "prev"]))

st.markdown(
    """
<style>
@import url('https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;500;600;700&display=swap');
.stApp, .stApp p, .stApp button, .stApp input, .stApp h1, .stApp h2, .stApp h3 {
    font-family: 'IBM Plex Sans', system-ui, sans-serif;
}
.stApp {background: #f5f6f8;}
section[data-testid="stSidebar"] button > div {width: 100%; justify-content: flex-start;}
#MainMenu, footer {visibility: hidden;}
header[data-testid="stHeader"] {background: transparent;}
.block-container {max-width: 1040px; padding-top: 2.5rem;}

section[data-testid="stSidebar"] {background: #111b2e;}
section[data-testid="stSidebar"] p, section[data-testid="stSidebar"] h2 {color: #e6eaf2;}
section[data-testid="stSidebar"] button {
    background: transparent; border: 0; justify-content: flex-start;
}
section[data-testid="stSidebar"] button[kind="primary"] {
    background: rgba(255,255,255,.1); box-shadow: inset 3px 0 #4cc2aa;
}
section[data-testid="stSidebar"] button:hover {background: rgba(255,255,255,.07);}

.title {font-size: 26px; font-weight: 700; line-height: 1.25;}
.subtitle {color: #5d687a; margin: 4px 0 14px;}
.stats {
    display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
    gap: 1px; background: #e1e4ea; border: 1px solid #e1e4ea;
    border-radius: 8px; overflow: hidden; margin: 8px 0 16px;
}
.stat {background: #fff; padding: 16px 18px;}
.stat small {display: block; color: #5d687a; font-size: 12px;}
.stat b {display: block; font-size: 26px; line-height: 1.35;}
.stat span {color: #5d687a; font-size: 12px;}
.head {
    display: flex; flex-wrap: wrap; justify-content: space-between; gap: 6px;
    font-weight: 700; padding-bottom: 8px; border-bottom: 1px solid #e1e4ea;
}
.head span {font-weight: 400; font-size: 13px; color: #5d687a;}
.code {color: #5d687a; font-size: 12px;}
.chart {
    display: grid; grid-template-columns: repeat(8, 1fr); gap: 8px;
    height: 170px; background: #fff; border: 1px solid #e1e4ea;
    border-radius: 8px; padding: 14px; margin-bottom: 16px;
}
.col {
    display: flex; flex-direction: column; justify-content: flex-end;
    align-items: center; font-size: 12px; color: #5d687a; min-width: 0;
}
.col i {width: 100%; max-width: 38px; background: #0f6b5c; border-radius: 3px 3px 0 0;}
</style>
""",
    unsafe_allow_html=True,
)


def grade_key(prefix, sem, code):
    return f"{prefix}_{sem}_{code}"


# Streamlit drops the state of widgets that are not on screen.
# Re-assigning it on every run keeps grades when you switch semester or mode.
for prefix in PREFIXES.values():
    for sem, courses in CURRICULUM.items():
        for code, _, _ in courses:
            k = grade_key(prefix, sem, code)
            st.session_state[k] = st.session_state.get(k, "Skip")
for k, default in [("prev_cgpa", 0.0), ("prev_credits", 0.0),
                   ("sem", SEMESTERS[0]), ("show_all", False)]:
    st.session_state[k] = st.session_state.get(k, default)


def select_semester(sem):
    st.session_state.sem = sem
    st.session_state.show_all = False


def reset_all_grades():
    for prefix in PREFIXES.values():
        for sem, courses in CURRICULUM.items():
            for code, _, _ in courses:
                st.session_state[grade_key(prefix, sem, code)] = "Skip"


def compute_sem_stats(sem, prefix):
    points = credits = 0.0
    completed = 0
    for code, _, credit in CURRICULUM[sem]:
        gp = GRADE_POINTS[st.session_state[grade_key(prefix, sem, code)]]
        if gp is not None:
            points += gp * credit
            credits += credit
            completed += 1
    sgpa = points / credits if credits else None
    return sgpa, points, credits, completed


def classify_standing(cgpa, credits):
    if credits == 0:
        return "Awaiting Grades"
    if cgpa >= 9.0:
        return "First Class with Distinction"
    if cgpa >= 6.5:
        return "First Class"
    if cgpa >= 5.0:
        return "Second Class"
    return "Needs Review"


def fmt(value):
    return "—" if value is None else f"{value:.2f}"


def stat_strip(items):
    cells = "".join(
        f'<div class="stat"><small>{label}</small><b>{value}</b><span>{note}</span></div>'
        for label, value, note in items
    )
    st.markdown(f'<div class="stats">{cells}</div>', unsafe_allow_html=True)


def course_ledger(sem, prefix):
    sgpa, _, credits, done = compute_sem_stats(sem, prefix)
    with st.container(border=True):
        st.markdown(
            f'<div class="head">{sem}<span>SGPA {fmt(sgpa)} · {credits:g} credits · '
            f"{done}/{len(CURRICULUM[sem])} courses</span></div>",
            unsafe_allow_html=True,
        )
        for code, title, credit in CURRICULUM[sem]:
            key = grade_key(prefix, sem, code)
            info, grade, pts = st.columns([6, 2, 1], vertical_alignment="center")
            info.markdown(
                f'<div class="code">{code} · {credit:g} cr</div>{title}',
                unsafe_allow_html=True,
            )
            grade.selectbox(f"Grade for {title}", GRADE_OPTIONS, key=key,
                            label_visibility="collapsed")
            gp = GRADE_POINTS[st.session_state[key]]
            pts.markdown("–" if gp is None else f"**{gp * credit:g}**")


mode = st.session_state.get("mode", MODES[0])
prefix = PREFIXES[mode]

with st.sidebar:
    st.markdown("## PSNACET")
    st.markdown("B.E. CSE • Regulation 2022")
    for sem in SEMESTERS:
        sgpa = compute_sem_stats(sem, prefix)[0]
        selected = sem == st.session_state.sem and not (
            mode == MODES[0] and st.session_state.show_all
        )
        st.button(
            f"{sem}  ·  {fmt(sgpa)}",
            key=f"nav_{sem}",
            type="primary" if selected else "secondary",
            on_click=select_semester,
            args=(sem,),
            width="stretch",
        )

st.markdown(
    f'<div class="title">CGPA &amp; SGPA Calculator</div>'
    f'<div class="subtitle">Includes GE3152 (Heritage of Tamils) &amp; GE3252 (Tamils and '
    f"Technology). Total curriculum: {TOTAL_CREDITS:g} credits.</div>",
    unsafe_allow_html=True,
)
st.radio("Calculation Mode", MODES, key="mode", horizontal=True,
         label_visibility="collapsed")
current = st.session_state.sem

if mode == MODES[0]:
    stats = {sem: compute_sem_stats(sem, "full") for sem in SEMESTERS}
    points = sum(s[1] for s in stats.values())
    credits = sum(s[2] for s in stats.values())
    done = sum(s[3] for s in stats.values())
    cgpa = points / credits if credits else 0.0
    standing = classify_standing(cgpa, credits)

    stat_strip([
        ("Current CGPA", f"{cgpa:.2f}", "out of 10.00"),
        ("Standing", standing.replace("First Class with ", "") if credits else "—", standing),
        ("Credits Counted", f"{credits:g}", f"of {TOTAL_CREDITS:g} total"),
        ("Courses Entered", done, f"of {TOTAL_COURSES} courses"),
        ("Indicative %", f"{cgpa * 10:.1f}%", "CGPA × 10 (check univ rule)"),
    ])
    st.progress(min(credits / TOTAL_CREDITS, 1.0))
    st.toggle("Show all semesters", key="show_all")
    for sem in SEMESTERS if st.session_state.show_all else [current]:
        course_ledger(sem, "full")

    st.markdown("#### SGPA by semester")
    bars = "".join(
        f'<div class="col"><span>{"" if s[0] is None else f"{s[0]:.2f}"}</span>'
        f'<i style="height:{(s[0] or 0) * 11}px"></i><span>S{i}</span></div>'
        for i, s in enumerate(stats.values(), 1)
    )
    st.markdown(f'<div class="chart">{bars}</div>', unsafe_allow_html=True)

    st.markdown("#### Semester summary")
    summary = [
        {"Semester": sem, "SGPA": fmt(s[0]), "Credits": f"{s[2]:g}",
         "Completed": f"{s[3]}/{len(CURRICULUM[sem])}"}
        for sem, s in stats.items()
    ]
    st.dataframe(summary, hide_index=True, width="stretch")

    if credits:
        lines = [
            "PSNACET B.E. CSE (R2022) - CGPA Summary",
            f"Current CGPA: {cgpa:.2f} / 10.00 ({standing}) (Credits: {credits:g})",
            "",
        ] + [f"{r['Semester']}: SGPA {r['SGPA']} ({r['Credits']} cr)" for r in summary]
        st.download_button(
            "Download summary (.txt)",
            data="\n".join(lines),
            file_name="psnacet_cse_cgpa_summary.txt",
            mime="text/plain",
            type="primary",
        )

elif mode == MODES[1]:
    sgpa, _, credits, done = compute_sem_stats(current, "single")
    stat_strip([
        (f"{current} SGPA", fmt(sgpa), ""),
        ("Credits Counted", f"{credits:g}", ""),
        ("Courses Entered", f"{done}/{len(CURRICULUM[current])}", ""),
    ])
    course_ledger(current, "single")

else:
    left, right = st.columns(2)
    prev_cgpa = left.number_input("Previous CGPA", min_value=0.0, max_value=10.0,
                                  step=0.01, key="prev_cgpa")
    prev_credits = right.number_input("Previous Total Credits", min_value=0.0,
                                      max_value=200.0, step=0.5, key="prev_credits")
    sgpa, points, credits, _ = compute_sem_stats(current, "prev")
    total = prev_credits + credits
    new_cgpa = (prev_cgpa * prev_credits + points) / total if total else None
    stat_strip([
        ("New CGPA", fmt(new_cgpa), ""),
        ("Current SGPA", fmt(sgpa), ""),
        ("Total Credits", f"{total:g}", ""),
    ])
    course_ledger(current, "prev")

st.button("Reset all grades", on_click=reset_all_grades)
with st.expander("Grade scale"):
    st.dataframe(
        [{"Grade": k, "Point": v} for k, v in GRADE_POINTS.items() if v is not None],
        hide_index=True,
        width="stretch",
    )
    st.caption("Non-credit / Induction / NCC courses are excluded from GPA calculation.")
