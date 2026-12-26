
from pathlib import Path
import base64
import logging

import streamlit as st
import pandas as pd

from database.progress_repository import get_progress_history
from utils.styles import render_footer


# =========================================================
# 01. PATH CONFIGURATION
# =========================================================

BASE_DIR = Path(__file__).resolve().parent.parent

ASSETS_DIR = BASE_DIR / "assets"

logger = logging.getLogger(__name__)


# =========================================================
# 02. COLOUR THEME
# =========================================================

NAVY = "#123B6D"
BLUE = "#2878B5"
TEAL = "#087E8B"
CORAL = "#FF7F50"

LIGHT_BLUE = "#EAF4FF"
LIGHT_TEAL = "#E9F7F5"
LIGHT_CORAL = "#FFF1EB"

TEXT = "#26364A"
MUTED = "#64748B"


# =========================================================
# 03. ROBOT IMAGE DETECTION
# =========================================================

# Preferred filename
ROBOT_IMAGE = ASSETS_DIR / "skillbridge_robot.png"

# Alternative filenames, in case the image was saved
# using its original downloaded name.

if not ROBOT_IMAGE.is_file():

    alternative_names = [
        "a_clean_modern_futuristic_ui_hero_banner_style_i.png",
        "robot.png",
        "skillbridge_robot.jpg",
        "skillbridge_robot.jpeg",
    ]

    for filename in alternative_names:

        candidate = ASSETS_DIR / filename

        if candidate.is_file():
            ROBOT_IMAGE = candidate
            break


# Convert robot image into Base64 for CSS background use.

ROBOT_BACKGROUND = ""

if ROBOT_IMAGE.is_file():

    try:

        with open(ROBOT_IMAGE, "rb") as image_file:

            image_data = base64.b64encode(
                image_file.read()
            ).decode("utf-8")

        image_extension = ROBOT_IMAGE.suffix.lower()

        mime_type = (
            "image/jpeg"
            if image_extension in [".jpg", ".jpeg"]
            else "image/png"
        )

        ROBOT_BACKGROUND = (
            f"data:{mime_type};base64,{image_data}"
        )

    except Exception:

        logger.exception(
            "Unable to load the dashboard robot image."
        )


# =========================================================
# 04. GLOBAL DASHBOARD STYLING
# =========================================================

st.markdown(
    """
    <style>

    /* -----------------------------------------------
       MAIN DASHBOARD BACKGROUND
    ----------------------------------------------- */

    .stApp {

        background: linear-gradient(
            135deg,
            #f7fbff 0%,
            #eef6ff 48%,
            #f9fcff 100%
        );

    }

    .block-container {

        max-width: 1250px;

        padding-top: 2rem;
        padding-bottom: 2rem;

    }


    /* -----------------------------------------------
       HEADINGS
    ----------------------------------------------- */

    h1 {

        color: #123B6D !important;
        font-weight: 800 !important;

    }

    h2, h3 {

        color: #123B6D !important;
        font-weight: 700 !important;

    }


    /* -----------------------------------------------
       BODY TEXT
    ----------------------------------------------- */

    p, li {

        color: #26364A;

    }

    .stCaption {

        color: #64748B !important;

    }


    /* -----------------------------------------------
       DIVIDERS
    ----------------------------------------------- */

    hr {

        border-color: rgba(40, 120, 181, 0.15);

    }


    /* -----------------------------------------------
       NAVIGATION CARDS
    ----------------------------------------------- */

    div[data-testid="stVerticalBlockBorderWrapper"] {

        border-radius: 15px;

        border-color: rgba(40, 120, 181, 0.17);

        background-color: rgba(255, 255, 255, 0.88);

    }


    /* -----------------------------------------------
       BUTTONS
    ----------------------------------------------- */

    .stButton > button {

        background-color: #FF7F50;

        color: white;

        border: none;

        border-radius: 10px;

        font-weight: 650;

        padding: 0.65rem 1rem;

        transition: all 0.25s ease;

    }

    .stButton > button:hover {

        background-color: #ED7045;

        color: white;

        border: none;

        transform: translateY(-2px);

    }


    /* -----------------------------------------------
       ROBOT ANIMATION
    ----------------------------------------------- */

    @keyframes robotFloat {

        0%, 100% {

            background-position:
                right 50%;

        }

        50% {

            background-position:
                right calc(50% - 10px);

        }

    }


    /* -----------------------------------------------
       HERO SECTION
    ----------------------------------------------- */

    .st-key-dashboard_hero {

        position: relative;

        overflow: hidden;

        min-height: 350px;

        padding: 35px 38px;

        border-radius: 22px;

        background-color: #eef6ff;

        border: 1px solid rgba(40, 120, 181, 0.10);

        box-shadow:
            0 8px 25px rgba(18, 59, 109, 0.05);

    }

    /* Keep hero content above background */

    .st-key-dashboard_hero > div {

        position: relative;

        z-index: 2;

    }

    .st-key-dashboard_hero h2 {

        color: #123B6D !important;

    }

    .st-key-dashboard_hero p {

        color: #52677F;

    }


    /* -----------------------------------------------
       MOBILE RESPONSIVENESS
    ----------------------------------------------- */

    @media screen and (max-width: 768px) {

        .block-container {

            padding-top: 1rem;

        }

        h1 {

            font-size: 1.8rem !important;

        }

        .st-key-dashboard_hero {

            min-height: 470px;

            padding: 22px;

        }

    }

    </style>
    """,
    unsafe_allow_html=True
)


# =========================================================
# 05. APPLY ROBOT BACKGROUND TO HERO ONLY
# =========================================================

if ROBOT_BACKGROUND:

    st.markdown(
        f"""
        <style>

        .st-key-dashboard_hero {{

            background-image:

                linear-gradient(
                    90deg,
                    #eef6ff 0%,
                    rgba(238, 246, 255, 0.98) 28%,
                    rgba(238, 246, 255, 0.65) 48%,
                    rgba(238, 246, 255, 0.03) 72%
                ),

                url("{ROBOT_BACKGROUND}");

            background-repeat: no-repeat;

            background-position: right center;

            background-size:
                100% 100%,
                auto 100%;

            animation: robotFloat 6s ease-in-out infinite;

        }}

        @media screen and (max-width: 768px) {{

            .st-key-dashboard_hero {{

                background-position:
                    right bottom;

                background-size:
                    100% 100%,
                    auto 65%;

            }}

        }}

        </style>
        """,
        unsafe_allow_html=True
    )

else:

    logger.warning(
        "Robot background image not found in %s",
        ASSETS_DIR
    )


# =========================================================
# 06. HELPER FUNCTIONS
# =========================================================

def normalize_progress_history(data):
    """
    Convert supported progress-history formats
    into a valid pandas DataFrame.
    """

    if data is None:
        return pd.DataFrame()

    if isinstance(data, pd.DataFrame):
        return data.copy()

    if isinstance(data, list):

        if not data:
            return pd.DataFrame()

        if not all(isinstance(row, dict) for row in data):

            logger.warning(
                "Malformed progress-history records received."
            )

            return pd.DataFrame()

        return pd.DataFrame(data)

    logger.warning(
        "Unexpected progress-history type: %s",
        type(data).__name__
    )

    return pd.DataFrame()


def navigate_to_page(page_name):
    """
    Safely navigate to another Streamlit page.
    """

    page_path = BASE_DIR / "pages" / page_name

    if page_path.is_file():

        st.switch_page(str(page_path))

    else:

        logger.error(
            "Page not found: %s",
            page_path
        )

        st.error(
            "The requested page is currently unavailable."
        )


def render_navigation_card(title, description, message):
    """
    Reusable navigation card.
    """

    with st.container(border=True):

        st.markdown(f"### {title}")

        st.markdown(description)

        st.caption(message)


# =========================================================
# 07. STUDENT INFORMATION
# =========================================================

profile = st.session_state.get("student_profile")

if not isinstance(profile, dict):
    profile = {}

student_name = str(
    profile.get("name") or "Student"
).strip() or "Student"

target_career = str(
    profile.get("target_career")
    or "AI / Machine Learning Engineer"
).strip() or "AI / Machine Learning Engineer"

student_id = st.session_state.get("student_id")


# =========================================================
# 08. DASHBOARD HEADER
# =========================================================

st.title("SkillBridge AI")

st.caption(
    "Your journey from skills to career readiness starts here."
)

st.divider()


# =========================================================
# 09. HERO SECTION - ROBOT BACKGROUND
# =========================================================

with st.container(key="dashboard_hero"):

    st.markdown(
        f"## Welcome, {student_name}! 👋"
    )

    st.markdown(
        """
        Discover your strengths, identify skill gaps,
        and build the skills needed for your dream career.
        """
    )

    st.markdown(
        "**Learn. Improve. Prepare. Succeed.**"
    )

    st.write("")

    st.info(
        f"**Your Target Career:** {target_career}"
    )

    st.caption(
        "Your future begins with the skills you build today."
    )


st.divider()


# =========================================================
# 10. QUICK NAVIGATION
# =========================================================

st.header("Explore Your Platform")

st.caption(
    "Everything you need to prepare for your future career."
)

col1, col2, col3 = st.columns(3, gap="medium")


with col1:

    render_navigation_card(
        "🎯 Assessment",
        """
        Evaluate your current skills and
        create your student profile.
        """,
        "Evaluate your abilities"
    )


with col2:

    render_navigation_card(
        "📊 Skill Gap Analysis",
        """
        Compare your current skills with
        your career requirements.
        """,
        "Identify areas to improve"
    )


with col3:

    render_navigation_card(
        "🗺️ Career Roadmap",
        """
        Follow a structured learning path
        to improve your skills.
        """,
        "Plan your learning journey"
    )


st.divider()


# =========================================================
# 11. STUDENT PROGRESS
# =========================================================

st.header("Your Progress Overview")

st.caption(
    "Track your development as you move towards career readiness."
)

history_df = pd.DataFrame()

history_error = False


if student_id is None:

    st.info(
        "Complete your assessment to start tracking progress."
    )

else:

    try:

        progress_history = get_progress_history(student_id)

        history_df = normalize_progress_history(
            progress_history
        )

    except Exception:

        logger.exception(
            "Unable to load student progress history."
        )

        history_error = True


    if history_error:

        st.warning(
            "Your progress history is temporarily unavailable. "
            "Please try again later."
        )

    elif history_df.empty:

        st.info(
            "Your progress records will appear here after "
            "completing activities and assessments."
        )

    else:

        st.success(
            "Your progress records are available."
        )

        st.dataframe(
            history_df,
            width="stretch",
            hide_index=True
        )


st.divider()


# =========================================================
# 12. CAREER JOURNEY
# =========================================================

st.header("Your Career Journey")

st.caption(
    "Follow these steps to move towards your career goal."
)

steps = [
    (
        "01",
        "Assess Your Skills",
        "Understand your current strengths."
    ),
    (
        "02",
        "Identify Skill Gaps",
        "Discover the skills you need to improve."
    ),
    (
        "03",
        "Build Your Roadmap",
        "Follow a personalised learning path."
    ),
    (
        "04",
        "Track Your Progress",
        "Monitor your continuous development."
    )
]


for number, heading, description in steps:

    with st.container(border=True):

        col1, col2 = st.columns(
            [1, 8],
            vertical_alignment="center"
        )

        with col1:

            st.markdown(
                f"## {number}"
            )

        with col2:

            st.markdown(
                f"### {heading}"
            )

            st.caption(description)


st.divider()


# =========================================================
# 13. QUICK ACTIONS
# =========================================================

st.header("Quick Actions")

st.caption(
    "Continue your learning journey using the sections below."
)

left, middle, right = st.columns(3, gap="medium")


with left:

    if st.button(
        "Start Assessment",
        width="stretch"
    ):

        navigate_to_page("2_Assessment.py")


with middle:

    if st.button(
        "View Skill Gap",
        width="stretch"
    ):

        navigate_to_page("4_Skill_Gap.py")


with right:

    if st.button(
        "View Progress",
        width="stretch"
    ):

        navigate_to_page("7_Progress.py")


st.divider()


# =========================================================
# 14. MOTIVATIONAL SECTION
# =========================================================

with st.container(border=True):

    st.subheader(
        "✨ Your Growth Starts Here"
    )

    st.markdown(
        """
        **Every skill you learn builds your future.**

        Start small. Stay consistent. Keep growing.
        """
    )

    st.caption(
        "Learn • Practise • Improve • Achieve"
    )


# =========================================================
# 15. FOOTER
# =========================================================

render_footer()
