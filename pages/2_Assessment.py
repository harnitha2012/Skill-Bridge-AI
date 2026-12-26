import streamlit as st


# =========================================================
# PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="Assessment | SkillBridge AI",
    page_icon=":material/assignment:",
    layout="wide",
    initial_sidebar_state="expanded",
)


# =========================================================
# GLOBAL PAGE STYLE
# =========================================================

st.markdown(
    """
    <style>

    /* =====================================================
       MAIN BACKGROUND
       ===================================================== */

    .stApp {
        background: #F3F8FF;
    }

    [data-testid="stAppViewContainer"] {
        background: #F3F8FF;
    }

    [data-testid="stHeader"] {
        background: transparent;
    }


    /* =====================================================
       SIDEBAR
       ===================================================== */

    [data-testid="stSidebar"] {
        background: linear-gradient(
            180deg,
            #082B52 0%,
            #0B3B6E 55%,
            #0D477F 100%
        );
    }

    [data-testid="stSidebar"] * {
        color: white;
    }

    [data-testid="stSidebar"] .stRadio label {
        color: white !important;
    }

    [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {
        color: white;
    }


    /* =====================================================
       MAIN CONTENT WIDTH
       ===================================================== */

    .block-container {
        padding-top: 2rem;
        padding-bottom: 3rem;
        max-width: 1250px;
    }


    /* =====================================================
       HEADINGS
       ===================================================== */

    h1 {
        color: #082B52;
        font-weight: 800;
        letter-spacing: -0.5px;
    }

    h2 {
        color: #0B3B6E;
        font-weight: 750;
    }

    h3 {
        color: #124E78;
        font-weight: 700;
    }

    p {
        color: #425466;
    }


    /* =====================================================
       WHITE CARD STYLE
       ===================================================== */

    div[data-testid="stVerticalBlockBorderWrapper"] {
        background: white;
        border: 1px solid #DCE9F7;
        border-radius: 18px;
        padding: 1.25rem;
        box-shadow: 0 5px 18px rgba(8, 43, 82, 0.06);
    }


    /* =====================================================
       BUTTONS
       ===================================================== */

    .stButton > button {
        background: #FF7F50 !important;
        color: white !important;
        border: none !important;
        border-radius: 10px !important;
        padding: 0.65rem 1.25rem !important;
        font-weight: 700 !important;
        min-height: 42px;
        transition: 0.2s ease;
    }

    .stButton > button:hover {
        background: #F26F42 !important;
        color: white !important;
        border: none !important;
        transform: translateY(-1px);
    }


    /* =====================================================
       INPUTS
       ===================================================== */

    .stTextInput input,
    .stNumberInput input,
    .stSelectbox div[data-baseweb="select"],
    .stTextArea textarea {
        border-radius: 10px !important;
        border: 1px solid #C9D9EA !important;
        background: white !important;
    }


    /* =====================================================
       PROGRESS BAR
       ===================================================== */

    .stProgress > div > div > div > div {
        background-color: #2878C8 !important;
    }


    /* =====================================================
       SLIDERS
       ===================================================== */

    .stSlider [data-baseweb="slider"] {
        padding-top: 0.5rem;
    }


    /* =====================================================
       DIVIDERS
       ===================================================== */

    hr {
        border: none;
        border-top: 1px solid #DCE9F7;
        margin: 1.2rem 0;
    }


    /* =====================================================
       METRICS
       ===================================================== */

    [data-testid="stMetric"] {
        background: white;
        border: 1px solid #DCE9F7;
        border-radius: 14px;
        padding: 1rem;
    }

    [data-testid="stMetricLabel"] {
        color: #52708E !important;
    }

    [data-testid="stMetricValue"] {
        color: #082B52 !important;
        font-weight: 800;
    }

    </style>
    """,
    unsafe_allow_html=True,
)


# =========================================================
# DATABASE
# =========================================================

try:
    from database.database import (
        initialize_database,
        create_student,
        update_student,
    )
except ImportError:
    try:
        from database import (
            initialize_database,
            create_student,
            update_student,
        )
    except ImportError:
        initialize_database = None
        create_student = None
        update_student = None


# =========================================================
# INITIALIZE DATABASE
# =========================================================

if initialize_database:
    try:
        initialize_database()
    except Exception:
        pass


# =========================================================
# SIDEBAR
# =========================================================

with st.sidebar:

    st.markdown("## 🎓 SkillBridge AI")
    st.markdown("### Assessment")

    st.divider()

    st.markdown("**Your Career Journey**")

    st.markdown("📝 Assessment")
    st.markdown("🎯 Skill Gap")
    st.markdown("🗺️ Career Roadmap")
    st.markdown("💼 Micro Internship")
    st.markdown("📈 Progress")

    st.divider()

    if st.session_state.get("student_id"):
        st.success("Profile connected")
    else:
        st.info("Complete your assessment to create your profile.")


# =========================================================
# PAGE HEADER
# =========================================================

st.title("📝 Skill Assessment")

st.markdown(
    "Discover your current strengths, identify areas for improvement, "
    "and build a personalised career journey with SkillBridge AI."
)

st.write("")


# =========================================================
# PROGRESS INDICATOR
# =========================================================

progress_col1, progress_col2, progress_col3 = st.columns(3)

with progress_col1:
    st.metric("Step 1", "Assessment")

with progress_col2:
    st.metric("Step 2", "Skill Gap")

with progress_col3:
    st.metric("Step 3", "Career Roadmap")


st.write("")


# =========================================================
# PROFILE SECTION
# =========================================================

with st.container(border=True):

    st.subheader("👤 Student Profile")

    st.caption(
        "Tell us a little about yourself so SkillBridge AI can personalise "
        "your learning journey."
    )

    st.write("")

    col1, col2 = st.columns(2, gap="large")

    with col1:

        student_name = st.text_input(
            "Student Name",
            value=st.session_state.get("student_name", ""),
            placeholder="Enter your name",
        )

        class_level = st.selectbox(
            "Class / Education Level",
            [
                "Class 10",
                "Class 11",
                "Class 12",
                "Undergraduate",
                "Graduate",
            ],
            index=2,
        )

        school = st.text_input(
            "School / College",
            value=st.session_state.get("school", ""),
            placeholder="Enter your school or college",
        )

    with col2:

        target_career = st.selectbox(
            "Target Career",
            [
                "AI / Machine Learning Engineer",
                "Data Scientist",
                "Data Analyst",
                "Software Engineer",
                "Web Developer",
                "Cybersecurity Specialist",
                "Cloud Engineer",
                "Other",
            ],
            index=0,
        )

        experience_level = st.selectbox(
            "Experience Level",
            [
                "Beginner",
                "Intermediate",
                "Advanced",
            ],
            index=0,
        )


# =========================================================
# SKILLS SECTION
# =========================================================

st.write("")

with st.container(border=True):

    st.subheader("💡 Current Skill Levels")

    st.caption(
        "Rate your current confidence in each skill. "
        "There are no right or wrong answers."
    )

    st.write("")

    skill_col1, skill_col2 = st.columns(2, gap="large")

    with skill_col1:

        python_score = st.slider(
            "🐍 Python",
            min_value=0,
            max_value=100,
            value=35,
            step=5,
            help="Your current confidence with Python programming.",
        )

        st.progress(python_score / 100)

        sql_score = st.slider(
            "🗄️ SQL",
            min_value=0,
            max_value=100,
            value=25,
            step=5,
            help="Your current confidence with databases and SQL.",
        )

        st.progress(sql_score / 100)

        ml_score = st.slider(
            "🤖 Machine Learning",
            min_value=0,
            max_value=100,
            value=25,
            step=5,
            help="Your current understanding of machine learning concepts.",
        )

        st.progress(ml_score / 100)

    with skill_col2:

        data_score = st.slider(
            "📊 Data Analysis",
            min_value=0,
            max_value=100,
            value=55,
            step=5,
            help="Your current ability to analyse and interpret data.",
        )

        st.progress(data_score / 100)

        communication_score = st.slider(
            "💬 Communication",
            min_value=0,
            max_value=100,
            value=50,
            step=5,
            help="Your confidence in communicating ideas clearly.",
        )

        st.progress(communication_score / 100)

        problem_solving_score = st.slider(
            "🧩 Problem Solving",
            min_value=0,
            max_value=100,
            value=50,
            step=5,
            help="Your ability to approach and solve problems.",
        )

        st.progress(problem_solving_score / 100)


# =========================================================
# SKILL SUMMARY
# =========================================================

st.write("")

with st.container(border=True):

    st.subheader("📊 Assessment Summary")

    scores = [
        python_score,
        sql_score,
        ml_score,
        data_score,
        communication_score,
        problem_solving_score,
    ]

    average_score = sum(scores) / len(scores)

    summary_col1, summary_col2, summary_col3 = st.columns(3)

    with summary_col1:
        st.metric(
            "Average Skill Level",
            f"{average_score:.0f}%",
        )

    with summary_col2:
        strong_skills = sum(score >= 70 for score in scores)

        st.metric(
            "Strong Skills",
            strong_skills,
        )

    with summary_col3:
        development_skills = sum(score < 50 for score in scores)

        st.metric(
            "Skills to Develop",
            development_skills,
        )

    st.write("")

    st.progress(average_score / 100)

    if average_score >= 75:
        st.success(
            "Excellent starting point! You already have a strong foundation "
            "for your target career."
        )
    elif average_score >= 50:
        st.info(
            "Good foundation! Strengthening a few key skills can move you "
            "closer to your career goal."
        )
    else:
        st.warning(
            "Every expert starts somewhere. Focus on consistent practice "
            "and gradual improvement."
        )


# =========================================================
# SAVE ASSESSMENT
# =========================================================

st.write("")

button_col1, button_col2, button_col3 = st.columns([1, 2, 1])

with button_col2:

    if st.button(
        "Save Assessment & Continue →",
        use_container_width=True,
    ):

        if not student_name.strip():
            st.error("Please enter your name before continuing.")

        else:

            profile = {
                "name": student_name.strip(),
                "class_level": class_level,
                "school": school.strip(),
                "target_career": target_career,
                "experience_level": experience_level,
                "python": python_score,
                "sql": sql_score,
                "machine_learning": ml_score,
                "data_analysis": data_score,
                "communication": communication_score,
                "problem_solving": problem_solving_score,
            }

            try:

                # -------------------------------------------------
                # Existing student
                # -------------------------------------------------

                if st.session_state.get("student_id") and update_student:

                    update_student(
                        st.session_state["student_id"],
                        profile,
                    )

                    student_id = st.session_state["student_id"]

                # -------------------------------------------------
                # New student
                # -------------------------------------------------

                elif create_student:

                    student_id = create_student(profile)

                    st.session_state["student_id"] = student_id

                else:

                    student_id = None

                # -------------------------------------------------
                # Store profile in session
                # -------------------------------------------------

                st.session_state["student_name"] = student_name.strip()
                st.session_state["school"] = school.strip()
                st.session_state["target_career"] = target_career
                st.session_state["class_level"] = class_level
                st.session_state["experience_level"] = experience_level

                st.session_state["assessment_completed"] = True

                st.success(
                    "Assessment saved successfully! "
                    "Your SkillBridge AI journey is ready."
                )

                st.switch_page("pages/4_Skill_Gap.py")

                st.balloons()

            except Exception as e:

                st.error(
                    f"Unable to save the assessment. Please check your "
                    f"database configuration.\n\nError: {e}"
                )


# =========================================================
# NEXT STEP
# =========================================================

if st.session_state.get("assessment_completed"):

    st.write("")

    with st.container(border=True):

        st.subheader("🚀 What's Next?")

        st.markdown(
            "Your assessment is complete. SkillBridge AI can now analyse "
            "your current skills and identify the areas that need attention."
        )

        st.write("")

        next_col1, next_col2 = st.columns(2, gap="large")

        with next_col1:
            st.info(
                "**🎯 Skill Gap Analysis**\n\n"
                "Understand which skills you need to strengthen "
                "for your target career."
            )

        with next_col2:
            st.info(
                "**🗺️ Career Roadmap**\n\n"
                "Build a structured learning path based on your "
                "current skill profile."
            )


# =========================================================
# FOOTER
# =========================================================

st.write("")
st.divider()

st.caption(
    "SkillBridge AI • Learn • Practise • Build • Improve • Achieve"
)
