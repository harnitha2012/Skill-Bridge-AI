
import streamlit as st
from pathlib import Path

from utils.styles import apply_global_styles, render_footer


# ============================================================
# 01. PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="About | SkillBridge AI",
    page_icon="✨",
    layout="wide",
    initial_sidebar_state="expanded",
)

apply_global_styles()


# ============================================================
# 02. PROJECT PATHS
# ============================================================

BASE_DIR = Path(__file__).resolve().parent.parent

LOGO_PATH = BASE_DIR / "assets" / "skill_bridge_logo.png"


# ============================================================
# 03. BRAND THEME AND ANIMATIONS
# ============================================================

st.markdown(
    """
    <style>

    /* --------------------------------------------------------
       BRAND COLOURS
       -------------------------------------------------------- */

    :root {
        --sb-background: #EDF3FB;
        --sb-navy: #123B6D;
        --sb-teal: #087E8B;
        --sb-blue: #3B82C4;
        --sb-coral: #FF7F50;
        --sb-muted: #60758E;
        --sb-white: #FFFFFF;
    }

    /* --------------------------------------------------------
       PAGE BACKGROUND
       -------------------------------------------------------- */

    .stApp {
        background: linear-gradient(
            135deg,
            #EDF3FB 0%,
            #F5F8FD 48%,
            #EAF2FA 100%
        );
    }

    [data-testid="stMainBlockContainer"] {
        padding-top: 1.7rem;
        padding-bottom: 2.5rem;
        max-width: 1250px;
    }

    /* --------------------------------------------------------
       ANIMATION DEFINITIONS
       -------------------------------------------------------- */

    @keyframes sbFadeUp {
        from {
            opacity: 0;
            transform: translateY(22px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }

    @keyframes sbFadeIn {
        from {
            opacity: 0;
        }
        to {
            opacity: 1;
        }
    }

    @keyframes sbFloat {
        0%, 100% {
            transform: translateY(0);
        }
        50% {
            transform: translateY(-7px);
        }
    }

    @keyframes sbGlow {
        0%, 100% {
            box-shadow: 0 8px 25px rgba(8, 126, 139, 0.08);
        }
        50% {
            box-shadow: 0 12px 32px rgba(59, 130, 196, 0.19);
        }
    }

    @keyframes sbShine {
        0% {
            background-position: -200% center;
        }
        100% {
            background-position: 200% center;
        }
    }

    /* --------------------------------------------------------
       HERO
       -------------------------------------------------------- */

    .st-key-about_hero {
        background: linear-gradient(
            115deg,
            #123B6D 0%,
            #17517E 55%,
            #087E8B 100%
        );

        border-radius: 23px;
        padding: 27px 30px;
        border: 1px solid rgba(255,255,255,0.16);

        animation: sbFadeUp 0.8s ease both;

        box-shadow: 0 12px 32px rgba(18, 59, 109, 0.16);
    }

    .st-key-about_hero h1,
    .st-key-about_hero h2,
    .st-key-about_hero h3 {
        color: #FFFFFF !important;
    }

    .st-key-about_hero p,
    .st-key-about_hero [data-testid="stCaptionContainer"] {
        color: #E2EFFB !important;
    }

    .st-key-about_hero [data-testid="stImage"] {
        animation: sbFloat 5s ease-in-out infinite;
    }

    /* --------------------------------------------------------
       SECTION HEADINGS
       -------------------------------------------------------- */

    .about-section-label {
        color: #087E8B;
        font-size: 0.76rem;
        font-weight: 850;
        letter-spacing: 0.12em;
        text-transform: uppercase;
        margin-bottom: 3px;
    }

    .about-muted {
        color: #60758E;
        line-height: 1.7;
    }

    /* --------------------------------------------------------
       CARD ANIMATIONS
       -------------------------------------------------------- */

    [class*="st-key-about_card_"],
    [class*="st-key-about_feature_"],
    [class*="st-key-about_journey_"],
    [class*="st-key-about_sdg_"] {
        animation: sbFadeUp 0.7s ease both;
        transition:
            transform 0.25s ease,
            box-shadow 0.25s ease,
            border-color 0.25s ease;
    }

    [class*="st-key-about_card_"]:hover,
    [class*="st-key-about_feature_"]:hover,
    [class*="st-key-about_journey_"]:hover,
    [class*="st-key-about_sdg_"]:hover {
        transform: translateY(-5px);
        box-shadow: 0 12px 28px rgba(18, 59, 109, 0.12);
    }

    [class*="st-key-about_card_"],
    [class*="st-key-about_feature_"],
    [class*="st-key-about_journey_"],
    [class*="st-key-about_sdg_"] {
        background: #FFFFFF;
        border: 1px solid #DCE7F3;
        border-radius: 17px;
        padding: 17px;
    }

    /* --------------------------------------------------------
       FEATURE ICONS AND ACCENTS
       -------------------------------------------------------- */

    .about-number {
        color: #FF7F50;
        font-size: 0.78rem;
        font-weight: 850;
        letter-spacing: 0.10em;
    }

    .about-accent {
        color: #087E8B;
        font-weight: 800;
    }

    /* --------------------------------------------------------
       SDG PANELS
       -------------------------------------------------------- */

    .st-key-about_sdg_4 {
        border-top: 5px solid #3B82C4;
    }

    .st-key-about_sdg_8 {
        border-top: 5px solid #FF7F50;
    }

    /* --------------------------------------------------------
       FINAL BANNER
       -------------------------------------------------------- */

    .st-key-about_final {
        background: linear-gradient(
            110deg,
            #123B6D,
            #087E8B
        );

        border-radius: 21px;
        padding: 24px 28px;
        animation: sbGlow 5s ease-in-out infinite;
    }

    .st-key-about_final h2,
    .st-key-about_final h3 {
        color: #FFFFFF !important;
    }

    .st-key-about_final p {
        color: #E4F0FA !important;
    }

    /* --------------------------------------------------------
       DIVIDERS AND BUTTONS
       -------------------------------------------------------- */

    hr {
        border-color: #D5E2F0;
        margin-top: 1.5rem;
        margin-bottom: 1.5rem;
    }

    .stButton > button {
        border-radius: 10px;
        transition: all 0.25s ease;
    }

    .stButton > button:hover {
        transform: translateY(-2px);
    }

    /* --------------------------------------------------------
       ACCESSIBILITY
       -------------------------------------------------------- */

    @media (prefers-reduced-motion: reduce) {
        *,
        *::before,
        *::after {
            animation-duration: 0.01ms !important;
            animation-iteration-count: 1 !important;
            transition-duration: 0.01ms !important;
        }
    }

    /* --------------------------------------------------------
       MOBILE RESPONSIVENESS
       -------------------------------------------------------- */

    @media (max-width: 768px) {
        [data-testid="stMainBlockContainer"] {
            padding-left: 1rem;
            padding-right: 1rem;
        }

        .st-key-about_hero {
            padding: 20px;
        }

        .st-key-about_final {
            padding: 20px;
        }
    }

    </style>
    """,
    unsafe_allow_html=True,
)


# ============================================================
# 04. REUSABLE SECTION HEADING
# ============================================================

def section_heading(label, title, description=None):

    st.markdown(
        f'<div class="about-section-label">{label}</div>',
        unsafe_allow_html=True,
    )

    st.subheader(title)

    if description:
        st.caption(description)


# ============================================================
# 05. PAGE HEADER
# ============================================================

st.markdown(
    '<div class="about-section-label">DISCOVER OUR STORY</div>',
    unsafe_allow_html=True,
)

st.title("✨ About SkillBridge AI")

st.caption(
    "Bridging classroom learning, practical skills "
    "and the careers students dream of building."
)


# ============================================================
# 06. HERO SECTION
# ============================================================

with st.container(key="about_hero"):

    hero_left, hero_right = st.columns(
        [1.65, 1],
        gap="large",
        vertical_alignment="center",
    )

    with hero_left:

        st.caption("WELCOME TO SKILLBRIDGE AI")

        st.title("Bridging Skills. Building Futures.")

        st.write(
            "An AI-powered career-readiness platform designed "
            "to help students discover their potential, identify "
            "skill gaps and develop the abilities needed for "
            "their chosen careers."
        )

        st.write("")

        st.markdown(
            "**LEARN  ·  PRACTISE  ·  BUILD  ·  IMPROVE  ·  ACHIEVE**"
        )

        st.write(
            "One connected journey from understanding your "
            "strengths to preparing for future opportunities."
        )

    with hero_right:

        if LOGO_PATH.is_file():

            st.image(
                str(LOGO_PATH),
                use_container_width=True,
            )

        else:

            st.markdown("## SkillBridge AI")

            st.write(
                "An intelligent bridge between your current "
                "skills and your future career."
            )

        st.caption(
            "PERSONALIZED  •  PRACTICAL  •  CAREER-FOCUSED"
        )


# ============================================================
# 07. PROJECT INTRODUCTION
# ============================================================

st.write("")

section_heading(
    "01 · OUR IDENTITY",
    "Who We Are",
    "Understanding the purpose behind SkillBridge AI.",
)

st.write(
    "SkillBridge AI is a student-focused career-readiness "
    "platform that connects skill assessment, AI-powered "
    "analysis, structured learning and practical activities "
    "in one integrated environment."
)

st.write(
    "Students can explore their current abilities, understand "
    "what their target career requires and work towards "
    "improvement through a guided learning journey."
)

vision_col, mission_col = st.columns(2, gap="medium")

with vision_col:

    with st.container(
        border=True,
        key="about_card_vision",
    ):

        st.markdown("### :material/visibility: Our Vision")

        st.write(
            "To create a future where students have access "
            "to meaningful career guidance, structured learning "
            "and opportunities to continuously improve."
        )

with mission_col:

    with st.container(
        border=True,
        key="about_card_mission",
    ):

        st.markdown("### :material/track_changes: Our Mission")

        st.write(
            "To help learners understand their skills, identify "
            "development areas and take purposeful steps towards "
            "their career goals."
        )


# ============================================================
# 08. THE PROBLEM
# ============================================================

st.divider()

section_heading(
    "02 · THE CHALLENGE",
    "Why Was SkillBridge AI Needed?",
    "Understanding the challenges students face while preparing "
    "for future careers.",
)

problem_data = [
    (
        "01",
        "Lack of Career Direction",
        "Students may know their dream career but may not know "
        "which skills to develop or where to begin.",
    ),
    (
        "02",
        "Unidentified Skill Gaps",
        "Students may find it difficult to understand the "
        "difference between their existing abilities and "
        "career-related requirements.",
    ),
    (
        "03",
        "Limited Practical Exposure",
        "Academic knowledge becomes more meaningful when "
        "students can apply what they learn through practical "
        "activities and projects.",
    ),
]

problem_columns = st.columns(3, gap="medium")

for index, (number, title, description) in enumerate(problem_data):

    with problem_columns[index]:

        with st.container(
            border=True,
            key=f"about_card_problem_{number}",
        ):

            st.markdown(
                f'<div class="about-number">CHALLENGE {number}</div>',
                unsafe_allow_html=True,
            )

            st.markdown(f"### {title}")

            st.write(description)


# ============================================================
# 09. OUR SOLUTION
# ============================================================

st.divider()

section_heading(
    "03 · OUR SOLUTION",
    "How SkillBridge AI Bridges the Gap",
    "A connected process that turns career goals into "
    "meaningful learning steps.",
)

solution_left, solution_right = st.columns(2, gap="medium")

solution_data = [
    (
        "01",
        "Understand",
        "Personalized Assessment",
        "Evaluate current technical and professional skills "
        "to establish a starting point.",
    ),
    (
        "02",
        "Analyse",
        "AI Skill-Gap Analysis",
        "Identify areas that need improvement in relation "
        "to the student's target career.",
    ),
    (
        "03",
        "Develop",
        "Career Roadmap",
        "Organize learning into manageable stages and "
        "career-focused goals.",
    ),
    (
        "04",
        "Apply",
        "Practical Development",
        "Connect learning with interview practice, "
        "micro-internship activities and projects.",
    ),
]

for index, (number, stage, title, description) in enumerate(solution_data):

    column = solution_left if index % 2 == 0 else solution_right

    with column:

        with st.container(
            border=True,
            key=f"about_card_solution_{number}",
        ):

            st.markdown(
                f'<div class="about-number">STAGE {number} · {stage.upper()}</div>',
                unsafe_allow_html=True,
            )

            st.markdown(f"### {title}")

            st.write(description)


# ============================================================
# 10. PLATFORM FEATURES
# ============================================================

st.divider()

section_heading(
    "04 · OUR PLATFORM",
    "Everything You Need for Career Readiness",
    "Six connected modules that support the student's learning journey.",
)

features = [
    (
        "01",
        "🎯",
        "AI Assessment",
        "Understand current abilities, experience levels "
        "and career interests.",
    ),
    (
        "02",
        "🧠",
        "Skill Gap Analysis",
        "Discover the technical and professional skills "
        "that need further development.",
    ),
    (
        "03",
        "🗺️",
        "Career Roadmap",
        "Follow a structured and personalized learning path "
        "towards a target career.",
    ),
    (
        "04",
        "🎤",
        "Interview Simulator",
        "Practise interview situations and improve "
        "communication and confidence.",
    ),
    (
        "05",
        "💼",
        "Micro-Internships",
        "Apply learning through practical tasks and "
        "career-focused activities.",
    ),
    (
        "06",
        "📈",
        "Progress Tracking",
        "Monitor learning progress and recognize "
        "areas of improvement.",
    ),
]

feature_rows = [
    st.columns(3, gap="medium"),
    st.columns(3, gap="medium"),
]

for index, feature in enumerate(features):

    number, emoji, title, description = feature

    row_index = index // 3
    column_index = index % 3

    with feature_rows[row_index][column_index]:

        with st.container(
            border=True,
            key=f"about_feature_{number}",
        ):

            st.markdown(
                f'<div class="about-number">MODULE {number}</div>',
                unsafe_allow_html=True,
            )

            st.markdown(f"## {emoji}")

            st.markdown(f"### {title}")

            st.write(description)


# ============================================================
# 11. TECHNOLOGY STACK
# ============================================================

st.divider()

section_heading(
    "05 · TECHNOLOGY",
    "Technology Behind SkillBridge AI",
    "Tools and technologies used to develop the platform.",
)

technology_left, technology_right = st.columns(
    [1.1, 1.5],
    gap="large",
)

with technology_left:

    with st.container(
        border=True,
        key="about_card_technology",
    ):

        st.markdown("### :material/code: Technology Stack")

        technologies = [
            ("Python", "Application programming"),
            ("Streamlit", "Interactive web application"),
            ("SQLite", "Database management"),
            ("Google Gemini", "AI-powered analysis"),
            ("VS Code", "Development environment"),
        ]

        for technology, purpose in technologies:

            st.markdown(f"**{technology}**")

            st.caption(purpose)

            st.write("")

with technology_right:

    with st.container(
        border=True,
        key="about_card_workflow",
    ):

        st.markdown("### :material/account_tree: How the Platform Works")

        workflow = [
            "Student enters profile information.",
            "Skills are assessed and recorded.",
            "AI analyses relevant skill gaps.",
            "A career roadmap guides development.",
            "Students practise through activities.",
            "Progress is monitored over time.",
        ]

        for index, step in enumerate(workflow):

            st.markdown(
                f"**{index + 1}.** {step}"
            )


# ============================================================
# 12. STUDENT LEARNING JOURNEY
# ============================================================

st.divider()

section_heading(
    "06 · THE LEARNING JOURNEY",
    "From Potential to Progress",
    "The central workflow that connects all the platform modules.",
)

journey = [
    (
        "01",
        "Assess",
        "Understand your current skills and career interests.",
    ),
    (
        "02",
        "Identify",
        "Discover the skills that need further development.",
    ),
    (
        "03",
        "Develop",
        "Follow a structured roadmap and practise new skills.",
    ),
    (
        "04",
        "Improve",
        "Track development and work towards career readiness.",
    ),
]

journey_columns = st.columns(4, gap="medium")

for index, (number, title, description) in enumerate(journey):

    with journey_columns[index]:

        with st.container(
            border=True,
            key=f"about_journey_{number}",
        ):

            st.markdown(
                f'<div class="about-number">STEP {number}</div>',
                unsafe_allow_html=True,
            )

            st.markdown(f"### {title}")

            st.write(description)


# ============================================================
# 13. SUSTAINABLE DEVELOPMENT GOALS
# ============================================================

st.divider()

section_heading(
    "07 · SOCIAL IMPACT",
    "Building a Better Future Through Education",
    "SkillBridge AI aligns its purpose with two United Nations "
    "Sustainable Development Goals.",
)


# ------------------------------------------------------------
# SDG 4
# ------------------------------------------------------------

with st.container(
    border=True,
    key="about_sdg_4",
):

    sdg4_left, sdg4_right = st.columns(
        [0.8, 2],
        gap="large",
        vertical_alignment="center",
    )

    with sdg4_left:

        st.markdown("## SDG 04")

        st.markdown("### Quality Education")

        st.caption("PRIMARY SDG")

    with sdg4_right:

        st.markdown("### Supporting Quality Education")

        st.write(
            "United Nations Sustainable Development Goal 4 "
            "aims to ensure inclusive and equitable quality "
            "education and promote lifelong learning opportunities "
            "for all."
        )

        st.write(
            "SkillBridge AI supports this goal by encouraging "
            "continuous learning, helping students identify "
            "skill gaps and providing structured career-focused "
            "learning guidance."
        )

        st.info(
            "Project connection: Personalized skill assessment, "
            "learning roadmaps and continuous skill development."
        )


st.write("")


# ------------------------------------------------------------
# SDG 8
# ------------------------------------------------------------

with st.container(
    border=True,
    key="about_sdg_8",
):

    sdg8_left, sdg8_right = st.columns(
        [0.8, 2],
        gap="large",
        vertical_alignment="center",
    )

    with sdg8_left:

        st.markdown("## SDG 08")

        st.markdown("### Decent Work and Economic Growth")

        st.caption("SECONDARY SDG")

    with sdg8_right:

        st.markdown("### Preparing Students for Future Opportunities")

        st.write(
            "United Nations Sustainable Development Goal 8 "
            "promotes sustained, inclusive and sustainable "
            "economic growth, productive employment and decent work."
        )

        st.write(
            "SkillBridge AI contributes to the spirit of this goal "
            "by supporting career readiness through skill development, "
            "interview practice, practical activities and career planning."
        )

        st.info(
            "Project connection: Career roadmaps, interview "
            "preparation and practical micro-internship activities."
        )


# ============================================================
# 14. DESIGN THINKING APPROACH
# ============================================================

st.divider()

section_heading(
    "08 · DESIGN THINKING",
    "Built Around Student Needs",
    "The project follows the five stages of the Design Thinking process.",
)

design_stages = [
    (
        "01",
        "Empathise",
        "Understand students' difficulties, expectations "
        "and career-readiness needs.",
    ),
    (
        "02",
        "Define",
        "Identify the gap between existing skills and "
        "career-related requirements.",
    ),
    (
        "03",
        "Ideate",
        "Explore ways to combine assessment, guidance "
        "and practical learning.",
    ),
    (
        "04",
        "Prototype",
        "Develop the SkillBridge AI application with "
        "connected learning modules.",
    ),
    (
        "05",
        "Test",
        "Evaluate the platform, identify issues and "
        "improve the user experience.",
    ),
]

design_columns = st.columns(5, gap="small")

for index, (number, title, description) in enumerate(design_stages):

    with design_columns[index]:

        with st.container(
            border=True,
            key=f"about_card_design_{number}",
        ):

            st.markdown(
                f'<div class="about-number">{number}</div>',
                unsafe_allow_html=True,
            )

            st.markdown(f"### {title}")

            st.caption(description)


# ============================================================
# 15. PROJECT SCOPE AND LIMITATIONS
# ============================================================

st.divider()

section_heading(
    "09 · OUR SCOPE",
    "What SkillBridge AI Aims to Do",
    "Understanding the purpose and boundaries of the platform.",
)

scope_left, scope_right = st.columns(2, gap="medium")

with scope_left:

    with st.container(
        border=True,
        key="about_card_scope",
    ):

        st.markdown("### :material/check_circle: What It Offers")

        st.write(
            "- Skill assessment and self-awareness"
        )

        st.write(
            "- AI-assisted skill-gap insights"
        )

        st.write(
            "- Career-focused learning roadmaps"
        )

        st.write(
            "- Interview and practical learning activities"
        )

        st.write(
            "- Student progress tracking"
        )

with scope_right:

    with st.container(
        border=True,
        key="about_card_limitations",
    ):

        st.markdown("### :material/info: What It Does Not Replace")

        st.write(
            "- Teachers and professional career counsellors"
        )

        st.write(
            "- Formal academic qualifications"
        )

        st.write(
            "- Real-world professional experience"
        )

        st.write(
            "- Independent career decisions"
        )

        st.write(
            "The platform provides guidance and learning support; "
            "it does not guarantee employment."
        )


# ============================================================
# 16. FUTURE SCOPE
# ============================================================

st.divider()

section_heading(
    "10 · LOOKING AHEAD",
    "The Future of SkillBridge AI",
    "Possible improvements that can make the platform "
    "more useful over time.",
)

future_items = [
    (
        "More Career Domains",
        "Expand career pathways to cover additional fields "
        "and professional interests.",
    ),
    (
        "Advanced Learning Analytics",
        "Provide deeper insights into student development "
        "and learning progress.",
    ),
    (
        "Expanded Practical Activities",
        "Introduce more project-based tasks and practical "
        "learning opportunities.",
    ),
    (
        "Improved AI Guidance",
        "Continue improving the relevance and usefulness "
        "of AI-generated learning suggestions.",
    ),
]

future_columns = st.columns(2, gap="medium")

for index, (title, description) in enumerate(future_items):

    with future_columns[index % 2]:

        with st.container(
            border=True,
            key=f"about_card_future_{index}",
        ):

            st.markdown(
                "### :material/auto_awesome: " + title
            )

            st.write(description)


# ============================================================
# 17. CLOSING BANNER
# ============================================================

st.divider()

with st.container(key="about_final"):


    st.write(
        "You do not have to know everything before you begin. "
        "Start by understanding your strengths, work on your "
        "gaps and keep moving towards your goals."
    )

    st.subheader(
        "Learn. Practise. Build. Improve. Achieve."
    )


# ============================================================
# 18. FOOTER
# ============================================================

render_footer()
