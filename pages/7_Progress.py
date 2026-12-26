import streamlit as st


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="Progress | SkillBridge AI",
    page_icon=":material/insights:",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ============================================================
# GLOBAL STYLES
# ============================================================

try:
    from utils.styles import apply_global_styles, render_footer

    apply_global_styles()

except Exception:
    render_footer = None


# ============================================================
# DASHBOARD-STYLE PAGE COLOURS
# ============================================================

BACKGROUND_TOP = "#f7fbff"
BACKGROUND_MIDDLE = "#eef6ff"
BACKGROUND_BOTTOM = "#f9fcff"

DARK_BLUE = "#082b52"
MEDIUM_BLUE = "#0b4f8a"
TEXT_DARK = "#26384a"
TEXT_MUTED = "#66788a"

CORAL = "#FF7F50"
CORAL_DARK = "#E9683C"

WHITE = "#ffffff"
BORDER = "#dce8f5"


# ============================================================
# NATIVE STREAMLIT THEME / PROGRESS BAR STYLING
# ============================================================
#
# This uses Streamlit's supported styling selectors only.
# No custom HTML content is used anywhere in this page.
#

st.markdown(
    f"""
    <style>

    .stApp {{
        background: linear-gradient(
            135deg,
            {BACKGROUND_TOP} 0%,
            {BACKGROUND_MIDDLE} 50%,
            {BACKGROUND_BOTTOM} 100%
        );
    }}

    .block-container {{
        max-width: 1250px;
        padding-top: 2rem;
        padding-bottom: 2.5rem;
    }}

    section[data-testid="stSidebar"] {{
        background: linear-gradient(
            180deg,
            #082b52 0%,
            #0b3b6f 50%,
            #082b52 100%
        );
    }}

    section[data-testid="stSidebar"] * {{
        color: white;
    }}

    section[data-testid="stSidebar"] .stCaption {{
        color: #d8e8f7 !important;
    }}

    h1 {{
        color: {DARK_BLUE} !important;
        font-weight: 800 !important;
    }}

    h2 {{
        color: {DARK_BLUE} !important;
        font-weight: 750 !important;
    }}

    h3 {{
        color: {DARK_BLUE} !important;
        font-weight: 700 !important;
    }}

    p {{
        color: {TEXT_DARK};
    }}

    .stCaption {{
        color: {TEXT_MUTED} !important;
    }}

    div[data-testid="stMetric"] {{
        background-color: {WHITE};
        border: 1px solid {BORDER};
        border-radius: 16px;
        padding: 1rem;
        box-shadow: 0 4px 14px rgba(8, 43, 82, 0.06);
    }}

    div[data-testid="stMetricLabel"] {{
        color: {TEXT_MUTED} !important;
    }}

    div[data-testid="stMetricValue"] {{
        color: {DARK_BLUE} !important;
        font-weight: 800 !important;
    }}

    div[data-testid="stProgress"] > div {{
        background-color: #e6edf5;
        border-radius: 20px;
    }}

    div[data-testid="stProgress"] > div > div {{
        background-color: {CORAL} !important;
        border-radius: 20px;
    }}

    div[data-testid="stVerticalBlockBorderWrapper"] {{
        background-color: {WHITE};
        border-radius: 18px;
        border: 1px solid {BORDER};
        box-shadow: 0 5px 18px rgba(8, 43, 82, 0.06);
    }}

    .stButton > button {{
        background-color: {CORAL};
        color: white;
        border: none;
        border-radius: 10px;
        font-weight: 700;
    }}

    .stButton > button:hover {{
        background-color: {CORAL_DARK};
        color: white;
    }}

    hr {{
        border-color: {BORDER};
    }}

    </style>
    """,
    unsafe_allow_html=True,
)


# ============================================================
# SESSION STATE
# ============================================================

if "student_profile" not in st.session_state:
    st.session_state.student_profile = None

profile = st.session_state.student_profile


def get_profile_value(key, default=0):
    """Safely retrieve a value from the student profile."""

    if isinstance(profile, dict):
        return profile.get(key, default)

    return default


# ============================================================
# SKILL CALCULATION
# ============================================================

skill_keys = [
    "python",
    "sql",
    "machine_learning",
    "data_analysis",
    "communication",
    "problem_solving",
]


skill_values = []

for key in skill_keys:

    try:
        value = int(
            get_profile_value(key, 0) or 0
        )

    except Exception:
        value = 0

    value = max(
        0,
        min(value, 100)
    )

    skill_values.append(value)


if skill_values:

    skill_average = int(
        sum(skill_values) / len(skill_values)
    )

else:

    skill_average = 0


# ============================================================
# DATABASE HISTORY
# ============================================================

progress_history = []

try:

    from database.progress_repository import get_progress_history

    student_id = st.session_state.get("student_id")

    if student_id:

        progress_history = get_progress_history(
            student_id
        )

except Exception:

    progress_history = []


# ============================================================
# DEFAULT PROGRESS VALUES
# ============================================================

career_readiness = skill_average

project_progress = min(
    100,
    skill_average + 5
)

overall_progress = int(
    (career_readiness + project_progress) / 2
)

completed_projects = 0


# ============================================================
# DATABASE VALUES
# ============================================================

if progress_history:

    latest = progress_history[-1]

    if isinstance(latest, dict):

        try:
            career_readiness = int(
                latest.get(
                    "career_readiness",
                    career_readiness
                )
                or career_readiness
            )
        except Exception:
            pass

        try:
            project_progress = int(
                latest.get(
                    "project_progress",
                    project_progress
                )
                or project_progress
            )
        except Exception:
            pass

        try:
            overall_progress = int(
                latest.get(
                    "overall_progress",
                    overall_progress
                )
                or overall_progress
            )
        except Exception:
            pass

        try:
            completed_projects = int(
                latest.get(
                    "completed_projects",
                    completed_projects
                )
                or completed_projects
            )
        except Exception:
            pass


# ============================================================
# SAFE VALUES
# ============================================================

career_readiness = max(
    0,
    min(career_readiness, 100)
)

project_progress = max(
    0,
    min(project_progress, 100)
)

overall_progress = max(
    0,
    min(overall_progress, 100)
)

consistency = int(
    (career_readiness + skill_average) / 2
)

consistency = max(
    0,
    min(consistency, 100)
)


# ============================================================
# SIDEBAR
# ============================================================

with st.sidebar:

    st.markdown(
        "## SkillBridge AI"
    )

    st.caption(
        "Your personalised career development companion."
    )

    st.divider()

    st.info(
        "Learn • Practise • Build • Improve • Achieve",
        icon=":material/auto_awesome:",
    )


# ============================================================
# PAGE HEADER
# ============================================================

st.title(
    "🚀 Your Progress"
)

st.write(
    "Every skill you develop, every project you complete, "
    "and every challenge you overcome moves you one step "
    "closer to your career goals."
)

st.info(
    "🌱 Your progress is a journey, not a competition. "
    "Stay consistent, keep learning, and celebrate every improvement.",
    icon=":material/eco:",
)


# ============================================================
# PROGRESS SUMMARY
# ============================================================

st.subheader(
    "Progress at a Glance"
)

st.caption(
    "A simple snapshot of how far you have come."
)

summary_1, summary_2, summary_3, summary_4 = st.columns(
    4,
    gap="medium"
)


with summary_1:

    with st.container(border=True):

        st.caption(
            "CAREER READINESS"
        )

        st.metric(
            "Current Level",
            f"{career_readiness}%"
        )

        st.progress(
            career_readiness / 100
        )

        st.caption(
            "Building your career confidence."
        )


with summary_2:

    with st.container(border=True):

        st.caption(
            "PROJECT PROGRESS"
        )

        st.metric(
            "Current Level",
            f"{project_progress}%"
        )

        st.progress(
            project_progress / 100
        )

        st.caption(
            "Turning knowledge into practice."
        )


with summary_3:

    with st.container(border=True):

        st.caption(
            "OVERALL PROGRESS"
        )

        st.metric(
            "Current Level",
            f"{overall_progress}%"
        )

        st.progress(
            overall_progress / 100
        )

        st.caption(
            "Your complete learning journey."
        )


with summary_4:

    with st.container(border=True):

        st.caption(
            "PROJECTS COMPLETED"
        )

        st.metric(
            "Completed",
            completed_projects
        )

        st.caption(
            "Real-world experience matters."
        )


# ============================================================
# MOTIVATIONAL STATUS
# ============================================================

st.write("")

if overall_progress >= 80:

    st.success(
        "🌟 Outstanding progress! Your consistency is paying off. "
        "Keep pushing forward and continue preparing for your "
        "career journey.",
        icon=":material/stars:",
    )

elif overall_progress >= 60:

    st.success(
        "🚀 You are making strong progress! Keep strengthening "
        "your skills and turning your knowledge into practical experience.",
        icon=":material/rocket_launch:",
    )

elif overall_progress >= 30:

    st.info(
        "🌱 You are building momentum! Stay curious, practise "
        "regularly, and keep taking small steps toward your goal.",
        icon=":material/eco:",
    )

else:

    st.warning(
        "✨ Every great journey starts with a first step. "
        "Begin building your skills today and keep moving forward.",
        icon=":material/auto_awesome:",
    )


# ============================================================
# OVERALL JOURNEY
# ============================================================

st.divider()

st.subheader(
    "Your Career Journey"
)

st.caption(
    "See the bigger picture of your development."
)

journey_left, journey_right = st.columns(
    [1, 2],
    gap="large"
)


# ============================================================
# JOURNEY COMPLETION
# ============================================================

with journey_left:

    with st.container(border=True):

        st.subheader(
            "Journey Completion"
        )

        st.metric(
            "Overall",
            f"{overall_progress}%"
        )

        st.progress(
            overall_progress / 100
        )

        st.write("")

        if overall_progress >= 80:

            st.success(
                "Excellent progress",
                icon=":material/stars:",
            )

        elif overall_progress >= 60:

            st.info(
                "You are on track",
                icon=":material/trending_up:",
            )

        elif overall_progress >= 30:

            st.warning(
                "Momentum is building",
                icon=":material/rocket_launch:",
            )

        else:

            st.warning(
                "Your journey is beginning",
                icon=":material/flag:",
            )

        st.caption(
            "Keep taking one meaningful step at a time."
        )


# ============================================================
# DEVELOPMENT AREAS
# ============================================================

with journey_right:

    with st.container(border=True):

        st.subheader(
            "Development Areas"
        )

        st.caption(
            "Balance your learning, practice, and career preparation."
        )

        st.write(
            f"**Career Readiness** — {career_readiness}%"
        )

        st.progress(
            career_readiness / 100
        )

        st.write(
            f"**Project Development** — {project_progress}%"
        )

        st.progress(
            project_progress / 100
        )

        st.write(
            f"**Skill Development** — {skill_average}%"
        )

        st.progress(
            skill_average / 100
        )

        st.write(
            f"**Learning Consistency** — {consistency}%"
        )

        st.progress(
            consistency / 100
        )


# ============================================================
# PROGRESS HISTORY
# ============================================================

st.divider()

st.subheader(
    "📊 Progress Over Time"
)

st.caption(
    "Your growth becomes visible when you look back at each step."
)

chart_column, history_column = st.columns(
    [1.5, 1],
    gap="large"
)


# ============================================================
# CHART
# ============================================================

with chart_column:

    with st.container(border=True):

        st.markdown(
            "### Growth Journey"
        )

        chart_values = []

        if progress_history:

            for item in progress_history:

                if isinstance(item, dict):

                    value = item.get(
                        "overall_progress",
                        overall_progress
                    )

                    try:
                        value = int(value)
                    except Exception:
                        value = overall_progress

                    value = max(
                        0,
                        min(value, 100)
                    )

                    chart_values.append(
                        value
                    )

        if not chart_values:

            chart_values = [
                max(
                    10,
                    overall_progress - 40
                ),
                max(
                    15,
                    overall_progress - 30
                ),
                max(
                    20,
                    overall_progress - 20
                ),
                max(
                    25,
                    overall_progress - 10
                ),
                overall_progress
            ]

        chart_values = chart_values[-6:]

        st.line_chart(
            {
                "Overall Progress": chart_values
            },
            height=300
        )

        st.caption(
            "Your progress can change as you complete "
            "assessments, projects, and learning activities."
        )


# ============================================================
# ACHIEVEMENTS
# ============================================================

with history_column:

    with st.container(border=True):

        st.subheader(
            "🏆 Your Milestones"
        )

        st.caption(
            "Small achievements create meaningful progress."
        )

        achievement_count = 0

        if completed_projects > 0:

            st.success(
                f"**Projects Completed**\n\n"
                f"{completed_projects} project(s) completed.",
                icon=":material/task_alt:",
            )

            achievement_count += 1

        if skill_average >= 50:

            st.info(
                "**Skills Growing**\n\n"
                "Your core skills are developing.",
                icon=":material/trending_up:",
            )

            achievement_count += 1

        if career_readiness >= 50:

            st.success(
                "**Career Preparation**\n\n"
                "You are building your career readiness.",
                icon=":material/school:",
            )

            achievement_count += 1

        if overall_progress >= 25:

            st.warning(
                "**Learning Momentum**\n\n"
                "You have started building consistent progress.",
                icon=":material/bolt:",
            )

            achievement_count += 1

        if achievement_count == 0:

            st.info(
                "**Your Journey Begins**\n\n"
                "Complete your assessment to start tracking progress.",
                icon=":material/flag:",
            )

            st.info(
                "**Keep Learning**\n\n"
                "Develop your core skills through regular practice.",
                icon=":material/menu_book:",
            )

            st.info(
                "**Build Projects**\n\n"
                "Turn your knowledge into practical experience.",
                icon=":material/build:",
            )


# ============================================================
# SKILL DEVELOPMENT
# ============================================================

st.divider()

st.subheader(
    "Skill Development"
)

st.caption(
    "Your current skill levels based on your assessment."
)

skills = [
    ("Python", "python"),
    ("SQL", "sql"),
    ("Machine Learning", "machine_learning"),
    ("Data Analysis", "data_analysis"),
    ("Communication", "communication"),
    ("Problem Solving", "problem_solving"),
]

skill_columns = st.columns(
    3,
    gap="medium"
)


for index, (skill_name, key) in enumerate(skills):

    try:

        value = int(
            get_profile_value(
                key,
                0
            )
            or 0
        )

    except Exception:

        value = 0

    value = max(
        0,
        min(value, 100)
    )

    with skill_columns[index % 3]:

        with st.container(border=True):

            st.subheader(
                skill_name
            )

            st.metric(
                "Skill Level",
                f"{value}%"
            )

            st.progress(
                value / 100
            )

            if value >= 80:

                st.caption(
                    "🌟 Strong skill level"
                )

            elif value >= 60:

                st.caption(
                    "🚀 Good skill level"
                )

            elif value >= 30:

                st.caption(
                    "🌱 Developing skill"
                )

            else:

                st.caption(
                    "💡 More practice will help"
                )


# ============================================================
# MOTIVATION SECTION
# ============================================================

st.divider()

st.subheader(
    "💫 Keep Moving Forward"
)

st.write(
    "Career growth does not happen overnight. It is built through "
    "small improvements, consistent practice, meaningful projects, "
    "and the courage to keep learning."
)

st.info(
    "“Your current skill level is only a starting point. "
    "With consistency, curiosity, and practice, every learner "
    "can continue growing.”",
    icon=":material/lightbulb:",
)

st.success(
    "🌟 Keep learning. Keep building. Keep improving. "
    "Your future career is built one step at a time.",
    icon=":material/auto_awesome:",
)


# ============================================================
# FOOTER
# ============================================================

st.write("")

try:

    if render_footer:

        render_footer()

    else:

        st.caption(
            "SkillBridge AI • Career Progress"
        )

except Exception:

    st.caption(
        "SkillBridge AI • Career Progress"
    )

