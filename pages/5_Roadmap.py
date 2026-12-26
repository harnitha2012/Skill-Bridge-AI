import streamlit as st


# =========================================================
# PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="Career Roadmap | SkillBridge AI",
    page_icon=":material/map:",
    layout="wide",
    initial_sidebar_state="expanded",
)


# =========================================================
# GLOBAL COLORS
# =========================================================

BACKGROUND = "#F3F8FF"
DARK_BLUE = "#082B52"
MID_BLUE = "#0D477F"
LIGHT_BLUE = "#EAF4FF"
TEXT_BLUE = "#365875"
MUTED_BLUE = "#6B8197"
CORAL = "#FF7F50"
WHITE = "#FFFFFF"
BORDER = "#DCEAF7"
PROGRESS_BLUE = "#3B82C4"


# =========================================================
# PAGE BACKGROUND + GLOBAL STYLING
# =========================================================

st.markdown(
    f"""
    <style>

    .stApp {{
        background-color: {BACKGROUND};
    }}

    [data-testid="stSidebar"] {{
        background: linear-gradient(
            180deg,
            #082B52 0%,
            #0B3B6F 55%,
            #0D477F 100%
        );
    }}

    [data-testid="stSidebar"] * {{
        color: white;
    }}

    .main .block-container {{
        padding-top: 2rem;
        padding-bottom: 3rem;
        max-width: 1450px;
    }}

    h1, h2, h3 {{
        color: {DARK_BLUE} !important;
    }}

    p {{
        color: {TEXT_BLUE};
    }}

    .stProgress > div > div > div > div {{
        background-color: {PROGRESS_BLUE};
    }}

    .stButton > button {{
        border-radius: 10px;
        border: 1px solid {CORAL};
        background-color: {CORAL};
        color: white;
        font-weight: 700;
        min-height: 42px;
    }}

    .stButton > button:hover {{
        background-color: #F56F43;
        border-color: #F56F43;
        color: white;
    }}

    div[data-testid="stExpander"] {{
        background-color: {WHITE};
        border: 1px solid {BORDER};
        border-radius: 16px;
        margin-bottom: 14px;
    }}

    div[data-testid="stMetric"] {{
        background-color: {WHITE};
        border: 1px solid {BORDER};
        border-radius: 16px;
        padding: 16px;
        box-shadow: 0 4px 14px rgba(8, 43, 82, 0.05);
    }}

    div[data-testid="stMetricLabel"] {{
        color: {MUTED_BLUE};
    }}

    div[data-testid="stMetricValue"] {{
        color: {DARK_BLUE};
    }}

    </style>
    """,
    unsafe_allow_html=True,
)


# =========================================================
# SIDEBAR
# =========================================================

with st.sidebar:

    st.markdown("## 🎓 SkillBridge AI")
    st.caption("Your AI-powered career companion")

    st.divider()

    st.markdown("### Navigation")

    st.page_link(
        "pages/1_Dashboard.py",
        label="📊 Dashboard"
    )

    st.page_link(
        "pages/2_Assessment.py",
        label="📝 Assessment"
    )

    st.page_link(
        "pages/3_Interview.py",
        label="🎤 Interview"
    )

    st.page_link(
        "pages/4_Skill_Gap.py",
        label="🎯 Skill Gap"
    )

    st.page_link(
        "pages/5_Roadmap.py",
        label="🗺️ Career Roadmap"
    )

    st.page_link(
        "pages/6_Micro_Internship.py",
        label="💼 Micro Internship"
    )

    st.page_link(
        "pages/7_Progress.py",
        label="📈 Progress"
    )

    st.page_link(
        "pages/8_About.py",
        label="ℹ️ About"
    )

    st.divider()

    st.markdown("### Career Focus")

    st.info(
        "Follow your roadmap one step at a time. "
        "Learn, practise, build and improve."
    )


# =========================================================
# SESSION DATA
# =========================================================

student_name = st.session_state.get(
    "student_name",
    "Future Professional"
)

target_career = st.session_state.get(
    "target_career",
    "AI / Machine Learning Engineer"
)

experience_level = st.session_state.get(
    "experience_level",
    "Beginner"
)


# =========================================================
# HEADER
# =========================================================

st.title("🗺️ Career Roadmap")

st.write(
    "A structured learning path that turns your current skills "
    "into a clear journey toward your target career."
)

st.write("")


# =========================================================
# CAREER OVERVIEW CARD
# =========================================================

st.subheader("Your Career Direction")

career_left, career_right = st.columns([2.7, 1.3])

with career_left:

    st.markdown("### 🎯 Target Career")

    st.markdown(
        f"## {target_career}"
    )

    st.write(
        "Your roadmap combines technical skills, practical "
        "projects, professional preparation and continuous improvement."
    )

with career_right:

    st.metric(
        "Current Level",
        experience_level
    )

    st.metric(
        "Roadmap Stages",
        "5"
    )


st.write("")


# =========================================================
# OVERALL ROADMAP PROGRESS
# =========================================================

st.subheader("Roadmap Overview")

overview_left, overview_middle, overview_right = st.columns(3)

with overview_left:
    st.metric(
        "Foundation",
        "75%"
    )

with overview_middle:
    st.metric(
        "AI & Data Skills",
        "60%"
    )

with overview_right:
    st.metric(
        "Career Readiness",
        "45%"
    )

st.progress(
    0.60,
    text="Overall roadmap progress • 60%"
)

st.write("")


# =========================================================
# CAREER JOURNEY
# =========================================================

st.subheader("Your Career Journey")

journey_1, journey_2, journey_3 = st.columns(3)

with journey_1:

    st.markdown("### 01")

    st.markdown("#### Build Foundations")

    st.write(
        "Strengthen Python, SQL, mathematics and "
        "problem-solving fundamentals."
    )

    st.progress(
        0.75,
        text="Foundation • 75%"
    )

    st.caption(
        "Python • SQL • Logic • Statistics"
    )


with journey_2:

    st.markdown("### 02")

    st.markdown("#### Develop AI Skills")

    st.write(
        "Move from fundamentals into data analysis, "
        "machine learning and AI concepts."
    )

    st.progress(
        0.60,
        text="AI Skills • 60%"
    )

    st.caption(
        "Data Analysis • ML • AI • Model Evaluation"
    )


with journey_3:

    st.markdown("### 03")

    st.markdown("#### Build Projects")

    st.write(
        "Apply your knowledge by creating meaningful "
        "projects that demonstrate practical ability."
    )

    st.progress(
        0.40,
        text="Projects • 40%"
    )

    st.caption(
        "Portfolio • GitHub • Real-world Problems"
    )


st.write("")


journey_4, journey_5 = st.columns(2)

with journey_4:

    st.markdown("### 04")

    st.markdown("#### Build Your Professional Profile")

    st.write(
        "Develop your resume, portfolio, communication "
        "skills and professional presentation."
    )

    st.progress(
        0.35,
        text="Professional Profile • 35%"
    )

    st.caption(
        "Resume • Portfolio • Communication"
    )


with journey_5:

    st.markdown("### 05")

    st.markdown("#### Become Career Ready")

    st.write(
        "Practise interviews, gain practical exposure "
        "and prepare for internships and opportunities."
    )

    st.progress(
        0.25,
        text="Career Readiness • 25%"
    )

    st.caption(
        "Interview • Internship • Applications"
    )


st.write("")


# =========================================================
# DETAILED ROADMAP
# =========================================================

st.subheader("Detailed Learning Roadmap")


# ---------------------------------------------------------
# STAGE 1
# ---------------------------------------------------------

with st.expander(
    "01  |  Build Your Foundation",
    expanded=True
):

    st.markdown("### Start with the fundamentals")

    st.write(
        "Before moving into advanced AI, build confidence "
        "with the core concepts that support your entire career."
    )

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("**Python Programming**")

        st.progress(
            0.75,
            text="75%"
        )

        st.caption(
            "Variables • Functions • Loops • Data Structures • OOP"
        )

    with col2:

        st.markdown("**SQL & Databases**")

        st.progress(
            0.60,
            text="60%"
        )

        st.caption(
            "Queries • Filtering • Joins • Aggregation"
        )

    st.write("")

    col3, col4 = st.columns(2)

    with col3:

        st.markdown("**Mathematical Thinking**")

        st.progress(
            0.50,
            text="50%"
        )

        st.caption(
            "Statistics • Probability • Logical Thinking"
        )

    with col4:

        st.markdown("**Problem Solving**")

        st.progress(
            0.60,
            text="60%"
        )

        st.caption(
            "Algorithms • Patterns • Analytical Thinking"
        )


# ---------------------------------------------------------
# STAGE 2
# ---------------------------------------------------------

with st.expander(
    "02  |  Develop AI & Data Skills",
    expanded=True
):

    st.markdown("### Turn knowledge into AI capability")

    st.write(
        "Learn how data is collected, analysed and used "
        "to create intelligent systems."
    )

    skills = [
        ("Data Analysis", 0.70),
        ("Machine Learning", 0.55),
        ("Python for AI", 0.65),
        ("Model Evaluation", 0.45),
    ]

    for skill_name, progress in skills:

        st.markdown(f"**{skill_name}**")

        st.progress(
            progress,
            text=f"{int(progress * 100)}%"
        )

        st.write("")


# ---------------------------------------------------------
# STAGE 3
# ---------------------------------------------------------

with st.expander(
    "03  |  Build Real Projects",
    expanded=True
):

    st.markdown("### Learn by building")

    st.write(
        "Projects transform theoretical knowledge into "
        "evidence of what you can actually create."
    )

    project_1, project_2, project_3 = st.columns(3)

    with project_1:

        st.markdown("### 📊")

        st.markdown("#### Data Project")

        st.write(
            "Analyse a real-world dataset and communicate "
            "useful insights."
        )

        st.progress(
            0.60,
            text="60%"
        )

    with project_2:

        st.markdown("### 🤖")

        st.markdown("#### ML Project")

        st.write(
            "Train and evaluate a machine learning model "
            "on a meaningful problem."
        )

        st.progress(
            0.45,
            text="45%"
        )

    with project_3:

        st.markdown("### 🚀")

        st.markdown("#### AI Application")

        st.write(
            "Create an interactive AI-powered application "
            "that solves a practical problem."
        )

        st.progress(
            0.30,
            text="30%"
        )


# ---------------------------------------------------------
# STAGE 4
# ---------------------------------------------------------

with st.expander(
    "04  |  Build Your Professional Profile",
    expanded=True
):

    st.markdown("### Showcase what you can do")

    st.write(
        "A strong professional profile helps communicate "
        "your skills, projects and achievements clearly."
    )

    profile_col1, profile_col2 = st.columns(2)

    with profile_col1:

        st.checkbox(
            "Create a focused resume",
            key="roadmap_resume"
        )

        st.checkbox(
            "Build a GitHub project portfolio",
            key="roadmap_github"
        )

        st.checkbox(
            "Document project achievements",
            key="roadmap_documentation"
        )

    with profile_col2:

        st.checkbox(
            "Practise explaining technical concepts",
            key="roadmap_communication"
        )

        st.checkbox(
            "Improve professional communication",
            key="roadmap_professional"
        )

        st.checkbox(
            "Prepare a project showcase",
            key="roadmap_showcase"
        )


# ---------------------------------------------------------
# STAGE 5
# ---------------------------------------------------------

with st.expander(
    "05  |  Become Career Ready",
    expanded=True
):

    st.markdown("### Prepare for real opportunities")

    st.write(
        "Combine your technical skills with interview "
        "practice and practical experience."
    )

    ready_1, ready_2, ready_3, ready_4 = st.columns(4)

    with ready_1:

        st.markdown("### 🎤")

        st.markdown("**Interview**")

        st.caption(
            "Technical and behavioural practice"
        )

    with ready_2:

        st.markdown("### 💼")

        st.markdown("**Internship**")

        st.caption(
            "Gain practical experience"
        )

    with ready_3:

        st.markdown("### 📄")

        st.markdown("**Resume**")

        st.caption(
            "Present your strengths clearly"
        )

    with ready_4:

        st.markdown("### 🌐")

        st.markdown("**Portfolio**")

        st.caption(
            "Showcase your best work"
        )


st.write("")


# =========================================================
# PRIORITY SKILLS
# =========================================================

st.subheader("Priority Skills")

skill_left, skill_right = st.columns(2)

with skill_left:

    st.markdown("### Technical Skills")

    st.markdown("**Python**")
    st.progress(0.75, text="75%")

    st.markdown("**SQL**")
    st.progress(0.60, text="60%")

    st.markdown("**Machine Learning**")
    st.progress(0.55, text="55%")

    st.markdown("**Data Analysis**")
    st.progress(0.70, text="70%")


with skill_right:

    st.markdown("### Professional Skills")

    st.markdown("**Communication**")
    st.progress(0.65, text="65%")

    st.markdown("**Problem Solving**")
    st.progress(0.60, text="60%")

    st.markdown("**Project Building**")
    st.progress(0.45, text="45%")

    st.markdown("**Interview Readiness**")
    st.progress(0.35, text="35%")


st.write("")


# =========================================================
# MILESTONES
# =========================================================

st.subheader("Recommended Milestones")

milestone_1, milestone_2, milestone_3 = st.columns(3)

with milestone_1:

    st.markdown("### 🌱 Foundation")

    st.write(
        "Complete Python, SQL and core analytical concepts."
    )

    st.progress(
        0.75,
        text="In Progress"
    )


with milestone_2:

    st.markdown("### 🛠️ Portfolio")

    st.write(
        "Build and document practical data and AI projects."
    )

    st.progress(
        0.45,
        text="Building"
    )


with milestone_3:

    st.markdown("### 🚀 Career Ready")

    st.write(
        "Practise interviews and gain real-world experience."
    )

    st.progress(
        0.25,
        text="Upcoming"
    )


st.write("")


# =========================================================
# MOTIVATION
# =========================================================

st.info(
    "🌟 Remember: you do not need to master everything at once. "
    "Focus on one skill, practise it consistently, build something "
    "with it, and then take the next step."
)


# =========================================================
# NEXT STEP
# =========================================================

st.subheader("Ready for Your Next Step?")

next_left, next_right = st.columns([3, 1])

with next_left:

    st.write(
        "Use your SkillBridge AI Progress page to track your "
        "development and identify what to work on next."
    )

with next_right:

    if st.button(
        "View My Progress",
        type="primary",
        use_container_width=True
    ):
        st.switch_page("pages/7_Progress.py")


# =========================================================
# FOOTER
# =========================================================

st.divider()

st.caption(
    "SkillBridge AI  •  Learn • Practise • Build • Improve • Achieve"
)

