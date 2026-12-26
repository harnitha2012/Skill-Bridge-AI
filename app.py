
import base64
import hashlib
from pathlib import Path

import streamlit as st

from database.database import (
    get_connection,
    initialize_database,
)
from utils.styles import apply_global_styles


# ============================================================
# 01. PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="SkillBridge AI",
    page_icon=":material/school:",
    layout="wide",
    initial_sidebar_state="collapsed",
)

apply_global_styles()


# ============================================================
# 02. PROJECT PATHS
# ============================================================

BASE_DIR = Path(__file__).resolve().parent

ASSETS_DIR = BASE_DIR / "assets"

LOGO_PATH = ASSETS_DIR / "skill_bridge_logo.png"

ROBOT_IMAGE_PATH = ASSETS_DIR / "skillbridge_robot.png"


# ============================================================
# 03. DATABASE INITIALIZATION
# ============================================================

initialize_database()


def initialize_auth_table():
    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS auth_users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT NOT NULL UNIQUE,
                password_hash TEXT NOT NULL,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
            """
        )
        connection.commit()

    finally:
        connection.close()


initialize_auth_table()


# ============================================================
# 04. PASSWORD HANDLING
# ============================================================

def hash_password(password):
    return hashlib.sha256(
        password.encode("utf-8")
    ).hexdigest()


# ============================================================
# 05. REGISTER USER
# ============================================================

def register_user(username, password):

    username = username.strip().lower()

    if len(username) < 3:
        return (
            False,
            "Username must contain at least 3 characters.",
        )

    if len(password) < 6:
        return (
            False,
            "Password must contain at least 6 characters.",
        )

    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute(
            """
            INSERT INTO auth_users (
                username,
                password_hash
            )
            VALUES (?, ?)
            """,
            (
                username,
                hash_password(password),
            ),
        )

        connection.commit()

    except Exception:
        return (
            False,
            "Unable to create account. "
            "Please check your username and try again.",
        )

    finally:
        connection.close()

    return (
        True,
        "Account created successfully. Please sign in.",
    )


# ============================================================
# 06. AUTHENTICATE USER
# ============================================================

def authenticate_user(username, password):

    username = username.strip().lower()

    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute(
            """
            SELECT
                id,
                username,
                password_hash
            FROM auth_users
            WHERE username = ?
            LIMIT 1
            """,
            (username,),
        )

        record = cursor.fetchone()

    finally:
        connection.close()

    if record is None:
        return None

    if record[2] != hash_password(password):
        return None

    return {
        "id": record[0],
        "username": record[1],
    }


# ============================================================
# 07. SESSION STATE
# ============================================================

if "authenticated" not in st.session_state:
    st.session_state.authenticated = False

if "auth_user_id" not in st.session_state:
    st.session_state.auth_user_id = None

if "auth_username" not in st.session_state:
    st.session_state.auth_username = ""


# ============================================================
# 08. LOGOUT
# ============================================================

def logout():

    st.session_state.authenticated = False
    st.session_state.auth_user_id = None
    st.session_state.auth_username = ""

    for key in (
        "student_profile",
        "student_id",
    ):
        st.session_state.pop(key, None)

    st.rerun()


# ============================================================
# 09. BRANDING
# ============================================================

def render_brand():

    if LOGO_PATH.exists():
        st.logo(
            str(LOGO_PATH),
            size="medium",
        )


# ============================================================
# 10. LOGIN HERO BACKGROUND
# ============================================================

def render_login_hero():

    background_image = ""

    if ROBOT_IMAGE_PATH.is_file():

        with open(ROBOT_IMAGE_PATH, "rb") as image_file:
            image_data = base64.b64encode(
                image_file.read()
            ).decode("utf-8")

        image_extension = ROBOT_IMAGE_PATH.suffix.lower()

        if image_extension in (".jpg", ".jpeg"):
            mime_type = "image/jpeg"
        elif image_extension == ".webp":
            mime_type = "image/webp"
        else:
            mime_type = "image/png"

        background_image = (
            f'url("data:{mime_type};base64,{image_data}")'
        )

    else:
        st.warning(
            "Robot image not found. Please check that "
            "skillbridge_robot.png is inside the assets folder."
        )

    if background_image:

        st.markdown(
            f"""
            <style>
            .st-key-login_hero {{
                background-image:
                    linear-gradient(
                        90deg,
                        rgba(247, 251, 255, 0.99) 0%,
                        rgba(238, 246, 255, 0.94) 38%,
                        rgba(238, 246, 255, 0.35) 72%,
                        rgba(238, 246, 255, 0.05) 100%
                    ),
                    {background_image};

                background-repeat: no-repeat, no-repeat;
                background-position: center, right center;
                background-size: 100% 100%, auto 100%;

                min-height: 320px;
                border-radius: 24px;
                border: 1px solid #dceafa;
                padding: 28px 34px;
                overflow: hidden;
                box-shadow: 0 8px 28px rgba(35, 85, 130, 0.07);
            }}

            .st-key-login_hero h1 {{
                color: #12365b;
                font-size: 2.35rem;
                font-weight: 750;
                line-height: 1.2;
            }}

            .st-key-login_hero p {{
                color: #405c78;
            }}

            @media (max-width: 768px) {{
                .st-key-login_hero {{
                    background-position: center, right bottom;
                    background-size: 100% 100%, auto 65%;
                    padding: 22px;
                }}

                .st-key-login_hero h1 {{
                    font-size: 1.8rem;
                }}
            }}
            </style>
            """,
            unsafe_allow_html=True,
        )

    else:

        st.markdown(
            """
            <style>
            .st-key-login_hero {
                background: linear-gradient(
                    120deg,
                    #f7fbff,
                    #eaf4ff,
                    #f9fcff
                );
                min-height: 320px;
                border-radius: 24px;
                border: 1px solid #dceafa;
                padding: 28px 34px;
            }
            </style>
            """,
            unsafe_allow_html=True,
        )


# ============================================================
# 11. LOGIN PAGE
# ============================================================

def login_page():

    # --------------------------------------------------------
    # BRAND LOGO
    # --------------------------------------------------------

    if LOGO_PATH.exists():

        logo_col, space_col = st.columns([1, 3])

        with logo_col:
            st.image(
                str(LOGO_PATH),
                width=190,
            )

    else:
        st.subheader(
            ":material/school: SkillBridge AI"
        )

    st.write("")

    # --------------------------------------------------------
    # HERO SECTION WITH ROBOT BACKGROUND
    # --------------------------------------------------------

    render_login_hero()

    with st.container(key="login_hero"):

        st.caption(
            "AI-POWERED CAREER READINESS PLATFORM"
        )

        st.title(
            "Welcome to SkillBridge AI!"
        )

        st.subheader(
            "Bridge Skills. Build Careers."
        )

        st.write(
            "Discover your strengths, identify skill gaps, "
            "and create a personalised roadmap towards "
            "your dream career."
        )

        st.markdown(
            "**Assess  ·  Analyse  ·  Learn  ·  Build  ·  Achieve**"
        )

    st.write("")

    # --------------------------------------------------------
    # LOGIN AND REGISTRATION
    # --------------------------------------------------------

    left_space, form_col, right_space = st.columns(
        [1, 1.15, 1]
    )

    with form_col:

        with st.container(border=True):

            st.subheader(
                ":material/login: Welcome Back"
            )

            st.caption(
                "Sign in or create your student account."
            )

            login_tab, register_tab = st.tabs(
                [
                    "Sign In",
                    "Create Account",
                ]
            )

            # ================================================
            # SIGN IN
            # ================================================

            with login_tab:

                username = st.text_input(
                    "Username",
                    placeholder="Enter your username",
                    key="login_username",
                )

                password = st.text_input(
                    "Password",
                    type="password",
                    placeholder="Enter your password",
                    key="login_password",
                )

                if st.button(
                    "Sign In",
                    icon=":material/login:",
                    type="primary",
                    use_container_width=True,
                    key="signin_button",
                ):

                    if not username.strip():

                        st.error(
                            "Please enter your username."
                        )

                    elif not password:

                        st.error(
                            "Please enter your password."
                        )

                    else:

                        user = authenticate_user(
                            username,
                            password,
                        )

                        if user is None:

                            st.error(
                                "Invalid username or password."
                            )

                        else:

                            st.session_state.authenticated = True

                            st.session_state.auth_user_id = (
                                user["id"]
                            )

                            st.session_state.auth_username = (
                                user["username"]
                            )

                            st.rerun()

            # ================================================
            # CREATE ACCOUNT
            # ================================================

            with register_tab:

                new_username = st.text_input(
                    "Choose Username",
                    placeholder="Create your username",
                    key="register_username",
                )

                new_password = st.text_input(
                    "Create Password",
                    type="password",
                    placeholder="Minimum 6 characters",
                    key="register_password",
                )

                confirm_password = st.text_input(
                    "Confirm Password",
                    type="password",
                    placeholder="Re-enter your password",
                    key="register_confirm",
                )

                if st.button(
                    "Create Account",
                    icon=":material/person_add:",
                    type="primary",
                    use_container_width=True,
                    key="create_account_button",
                ):

                    if not new_username.strip():

                        st.error(
                            "Please enter a username."
                        )

                    elif len(new_username.strip()) < 3:

                        st.error(
                            "Username must contain at least "
                            "3 characters."
                        )

                    elif len(new_password) < 6:

                        st.error(
                            "Password must contain at least "
                            "6 characters."
                        )

                    elif new_password != confirm_password:

                        st.error(
                            "Passwords do not match."
                        )

                    else:

                        success, message = register_user(
                            new_username,
                            new_password,
                        )

                        if success:
                            st.success(message)
                        else:
                            st.error(message)

    # --------------------------------------------------------
    # FEATURES
    # --------------------------------------------------------

    st.write("")
    st.divider()

    st.header("How It Works")

    f1, f2, f3 = st.columns(
        3,
        gap="medium",
    )

    with f1:

        with st.container(border=True):

            st.subheader(
                ":material/assignment: AI Assessment"
            )

            st.caption(
                "Understand your current skills "
                "and career readiness."
            )

    with f2:

        with st.container(border=True):

            st.subheader(
                ":material/analytics: Skill Gap Analysis"
            )

            st.caption(
                "Discover the skills you need "
                "to reach your target career."
            )

    with f3:

        with st.container(border=True):

            st.subheader(
                ":material/route: Career Roadmap"
            )

            st.caption(
                "Follow a personalised path "
                "towards career readiness."
            )

    st.divider()

    st.caption(
        "SkillBridge AI · Class 12 AI Project"
    )


# ============================================================
# 12. LOGIN ROUTER
# ============================================================

if not st.session_state.authenticated:

    login = st.Page(
        login_page,
        title="Login",
        icon=":material/login:",
        default=True,
    )

    navigation = st.navigation(
        [login],
        position="hidden",
    )

    navigation.run()

    st.stop()


# ============================================================
# 13. AUTHENTICATED BRANDING
# ============================================================

render_brand()


# ============================================================
# 14. PAGE DEFINITIONS
# ============================================================

dashboard_page = st.Page(
    "pages/1_Dashboard.py",
    title="Dashboard",
    icon=":material/dashboard:",
    default=True,
)

assessment_page = st.Page(
    "pages/2_Assessment.py",
    title="Assessment",
    icon=":material/assignment:",
)

interview_page = st.Page(
    "pages/3_Interview.py",
    title="Interview",
    icon=":material/record_voice_over:",
)

skill_gap_page = st.Page(
    "pages/4_Skill_Gap.py",
    title="Skill Gap Analysis",
    icon=":material/analytics:",
)

roadmap_page = st.Page(
    "pages/5_Roadmap.py",
    title="Career Roadmap",
    icon=":material/route:",
)

internship_page = st.Page(
    "pages/6_Micro_Internship.py",
    title="Micro-Internship",
    icon=":material/work:",
)

progress_page = st.Page(
    "pages/7_Progress.py",
    title="Progress",
    icon=":material/trending_up:",
)

about_page = st.Page(
    "pages/8_About.py",
    title="About",
    icon=":material/info:",
)


# ============================================================
# 15. HORIZONTAL TOP NAVIGATION
# ============================================================

navigation = st.navigation(
    [
        dashboard_page,
        assessment_page,
        skill_gap_page,
        roadmap_page,
        interview_page,
        internship_page,
        progress_page,
        about_page,
    ],
    position="top",
)


# ============================================================
# 16. STUDENT ACCOUNT BAR
# ============================================================

brand_col, account_col = st.columns(
    [4, 1.5],
    vertical_alignment="center",
)

with brand_col:

    st.caption(
        "Assess · Analyse · Learn · Build"
    )

with account_col:

    with st.popover(
        "Student Account",
        icon=":material/account_circle:",
        use_container_width=True,
    ):

        st.markdown(
            "**Student Account**"
        )

        st.write(
            st.session_state.auth_username
        )

        st.divider()

        if st.button(
            "Logout",
            icon=":material/logout:",
            use_container_width=True,
            key="logout_button",
        ):

            logout()


# ============================================================
# 17. RUN SELECTED PAGE
# ============================================================

navigation.run()
