import streamlit as st

try:
    st._config.set_option("theme.base", "light")
    st._config.set_option("theme.primaryColor", "#2563eb")
    st._config.set_option("theme.backgroundColor", "#f4f6fb")
    st._config.set_option("theme.secondaryBackgroundColor", "#ffffff")
    st._config.set_option("theme.textColor", "#0f172a")
    st._config.set_option("theme.font", "sans serif")
except Exception:
    pass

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

GRADE_OPTIONS = list(GRADE_POINTS.keys())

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

CUSTOM_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif;
}
.stApp {
    background: linear-gradient(180deg, #eef2ff 0%, #f4f6fb 220px, #f8fafc 100%);
    color: #0f172a;
}
.block-container {
    padding-top: 1.25rem;
    padding-bottom: 3rem;
    max-width: 1140px;
}
#MainMenu, footer, header[data-testid="stHeader"] {
    visibility: hidden;
}

.hero-card {
    position: relative;
    overflow: hidden;
    background: linear-gradient(125deg, #0b132b 0%, #1d4ed8 55%, #0284c7 100%);
    padding: 28px 32px;
    border-radius: 22px;
    color: #ffffff;
    margin-bottom: 18px;
    box-shadow: 0 18px 40px -18px rgba(15, 23, 42, 0.45);
    border: 1px solid rgba(255, 255, 255, 0.14);
}
.hero-flex {
    display: flex;
    flex-wrap: wrap;
    justify-content: space-between;
    align-items: center;
    gap: 18px;
}
.hero-badge {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    background: rgba(255, 255, 255, 0.16);
    border: 1px solid rgba(255, 255, 255, 0.25);
    padding: 5px 13px;
    border-radius: 999px;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 0.03em;
    margin-bottom: 10px;
}
.hero-title {
    font-size: 32px;
    font-weight: 800;
    margin: 0 0 6px 0;
    line-height: 1.15;
    letter-spacing: -0.02em;
}
.hero-sub {
    font-size: 14px;
    color: rgba(241, 245, 249, 0.9);
    margin: 0;
}
.hero-score {
    background: #ffffff;
    color: #0f172a;
    border-radius: 18px;
    padding: 14px 22px;
    min-width: 170px;
    text-align: right;
    box-shadow: 0 12px 26px rgba(2, 6, 23, 0.22);
}
.hero-score-lbl {
    font-size: 11px;
    font-weight: 800;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    color: #64748b;
}
.hero-score-val {
    font-size: 36px;
    font-weight: 800;
    color: #1d4ed8;
    line-height: 1.05;
    margin-top: 2px;
}
.hero-score-tag {
    font-size: 11.5px;
    font-weight: 600;
    color: #0f766e;
    margin-top: 3px;
}

.kpi-grid {
    display: grid;
    grid-template-columns: repeat(4, minmax(0, 1fr));
    gap: 14px;
    margin: 12px 0 18px 0;
}
@media (max-width: 820px) {
    .kpi-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); }
    .hero-title { font-size: 24px; }
}
.kpi-card {
    background: #ffffff;
    border: 1px solid #e2e8f0;
    border-radius: 16px;
    padding: 16px 18px;
    box-shadow: 0 4px 14px rgba(15, 23, 42, 0.04);
}
.kpi-label {
    font-size: 11px;
    color: #64748b;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.06em;
}
.kpi-val {
    font-size: 28px;
    font-weight: 800;
    color: #0f172a;
    margin-top: 5px;
    line-height: 1.1;
}
.kpi-note {
    font-size: 12px;
    color: #475569;
    margin-top: 4px;
}

.sem-banner {
    display: flex;
    flex-wrap: wrap;
    justify-content: space-between;
    gap: 8px;
    background: #eff6ff;
    border: 1px solid #bfdbfe;
    border-left: 4px solid #2563eb;
    padding: 11px 15px;
    border-radius: 12px;
    margin-top: 10px;
    font-size: 13.5px;
    color: #1e3a8a;
}

div[data-testid="stExpander"] {
    background: #ffffff;
    border: 1px solid #e2e8f0;
    border-radius: 16px;
    margin-bottom: 12px;
    box-shadow: 0 2px 8px rgba(15, 23, 42, 0.03);
    overflow: hidden;
}
div[data-testid="stExpander"] summary {
    font-weight: 700;
    font-size: 15px;
    color: #0f172a;
}
div[data-testid="stDataFrame"] {
    border: 1px solid #e2e8f0;
    border-radius: 14px;
    overflow: hidden;
}
div[data-testid="stRadio"] > div {
    background: #ffffff;
    padding: 6px 10px;
    border-radius: 14px;
    border: 1px solid #e2e8f0;
    width: fit-content;
}
</style>
"""

st.markdown(CUSTOM_CSS, unsafe_allow_html=True)

if "expand_all_sems" not in st.session_state:
    st.session_state.expand_all_sems = False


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


with st.sidebar:
    st.markdown("## ⚙️ Controls & Scale")
    st.caption("PSNACET • B.E. CSE (R2022)")
    st.dataframe(
        [{"Grade": k, "Point": v} for k, v in GRADE_POINTS.items() if v is not None],
        hide_index=True,
        use_container_width=True,
    )
    st.divider()
    st.button("🔄 Reset All Grades", on_click=reset_all_grades, use_container_width=True)
    st.info("Non-credit / Induction / NCC courses are excluded from GPA calculation.")

# Precompute live CGPA for hero banner
preview_pts = 0.0
preview_crs = 0.0
for sem_name, courses in CURRICULUM.items():
    for code, _, _ in courses:
        key = f"full_{sem_name}_{code}"
        if key not in st.session_state:
            st.session_state[key] = "Skip"
    _, pts, crs, _, _ = compute_sem_stats(sem_name, prefix="full")
    preview_pts += pts
    preview_crs += crs

preview_cgpa = (preview_pts / preview_crs) if preview_crs > 0 else 0.0
standing_tag = classify_standing(preview_cgpa, preview_crs)

st.markdown(
    f"""
    <div class="hero-card">
        <div class="hero-flex">
            <div>
                <div class="hero-badge">PSNACET • B.E. CSE (R2022)</div>
                <div class="hero-title">🎓 CGPA &amp; SGPA Calculator</div>
                <div class="hero-sub">Includes GE3152 (Heritage of Tamils) &amp; GE3252 (Tamils and Technology) • Total Curriculum: {TOTAL_CURRICULUM_CREDITS:g} Credits</div>
            </div>
            <div class="hero-score">
                <div class="hero-score-lbl">Live CGPA</div>
                <div class="hero-score-val">{preview_cgpa:.2f}</div>
                <div class="hero-score-tag">{standing_tag}</div>
            </div>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

ctrl_left, ctrl_right = st.columns([3, 1])
with ctrl_left:
    mode = st.radio(
        "Calculation Mode",
        ["Full (Sem 1–8)", "Single Sem", "Prev + Curr"],
        horizontal=True,
        label_visibility="collapsed",
    )
with ctrl_right:
    if mode == "Full (Sem 1–8)":
        toggle_label = "Collapse All" if st.session_state.expand_all_sems else "Expand All (1–8)"
        if st.button(toggle_label, use_container_width=True):
            st.session_state.expand_all_sems = not st.session_state.expand_all_sems
            st.rerun()

if mode == "Full (Sem 1–8)":
    overall_points = 0.0
    overall_credits = 0.0
    overall_completed = 0
    total_courses = sum(len(v) for v in CURRICULUM.values())
    sem_summaries = []
    all_rows = []

    for sem_name, courses in CURRICULUM.items():
        default_open = st.session_state.expand_all_sems or (
            sem_name in ["Semester I", "Semester II", "Semester III", "Semester IV"]
        )
        with st.expander(f"{sem_name}  ·  {len(courses)} courses", expanded=default_open):
            cols = st.columns(2, gap="medium")
            for idx, (code, title, credit) in enumerate(courses):
                key = f"full_{sem_name}_{code}"
                with cols[idx % 2]:
                    st.selectbox(
                        f"**{code}** — {title} ({credit:g} cr)",
                        GRADE_OPTIONS,
                        key=key,
                    )
            sgpa, pts, cr, done, rows = compute_sem_stats(sem_name, prefix="full")
            overall_points += pts
            overall_credits += cr
            overall_completed += done
            sgpa_text = f"{sgpa:.2f}" if sgpa is not None else "—"
            st.markdown(
                f'<div class="sem-banner"><span><b>{sem_name} SGPA:</b> {sgpa_text}</span><span><b>Credits Counted:</b> {cr:g} &nbsp;|&nbsp; <b>Courses:</b> {done}/{len(courses)}</span></div>',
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

    st.markdown(
        f"""
        <div class="kpi-grid">
            <div class="kpi-card">
                <div class="kpi-label">Current CGPA</div>
                <div class="kpi-val">{cgpa:.2f}</div>
                <div class="kpi-note">out of 10.00</div>
            </div>
            <div class="kpi-card">
                <div class="kpi-label">Credits Counted</div>
                <div class="kpi-val">{overall_credits:g}</div>
                <div class="kpi-note">of {TOTAL_CURRICULUM_CREDITS:g} total</div>
            </div>
            <div class="kpi-card">
                <div class="kpi-label">Courses Entered</div>
                <div class="kpi-val">{overall_completed}</div>
                <div class="kpi-note">of {total_courses} courses</div>
            </div>
            <div class="kpi-card">
                <div class="kpi-label">Indicative %</div>
                <div class="kpi-val">{pct_approx:.1f}%</div>
                <div class="kpi-note">CGPA × 10 (check univ rule)</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.progress(min(overall_credits / TOTAL_CURRICULUM_CREDITS, 1.0))

    st.markdown("### 📊 Semester Summary")
    st.dataframe(sem_summaries, hide_index=True, use_container_width=True)

    if all_rows:
        summary_lines = [
            "PSNACET B.E. CSE (R2022) - CGPA Summary",
            f"Current CGPA: {cgpa:.2f} / 10.00 ({standing_tag}) (Credits: {overall_credits:g})",
            "",
        ] + [f"{s['Semester']}: SGPA {s['SGPA']} ({s['Credits']} cr)" for s in sem_summaries]
        st.download_button(
            "⬇️ Download Summary (.txt)",
            data="\n".join(summary_lines),
            file_name="psnacet_cse_cgpa_summary.txt",
            mime="text/plain",
        )
    else:
        st.warning("குறைந்தது ஒரு சப்ஜெக்ட்டுக்காவது Grade செலக்ட் பண்ணுங்க.")

elif mode == "Single Sem":
    sem_name = st.selectbox("Select Semester", list(CURRICULUM.keys()))
    courses = CURRICULUM[sem_name]
    cols = st.columns(2, gap="medium")
    for idx, (code, title, credit) in enumerate(courses):
        key = f"single_{sem_name}_{code}"
        if key not in st.session_state:
            st.session_state[key] = "Skip"
        with cols[idx % 2]:
            st.selectbox(
                f"**{code}** — {title} ({credit:g} cr)",
                GRADE_OPTIONS,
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
    col1, col2 = st.columns(2, gap="large")
    prev_cgpa = col1.number_input("Previous CGPA", min_value=0.0, max_value=10.0, value=0.0, step=0.01)
    prev_credits = col2.number_input("Previous Total Credits", min_value=0.0, max_value=200)
