import streamlit as st
from pathlib import Path
from datetime import datetime
from io import BytesIO
from uuid import uuid4


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="Micro-Internship | SkillBridge AI",
    page_icon=":material/work_history:",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ============================================================
# CONSTANTS
# ============================================================

BACKGROUND = "#F3F8FF"
CORAL = "#FF7F50"
DARK_BLUE = "#082B52"
BLUE = "#2563EB"
LIGHT_BLUE = "#EAF3FF"
TEXT_DARK = "#17324D"
TEXT_MUTED = "#64748B"

TOTAL_PROJECTS = 3

BASE_DIR = Path(__file__).resolve().parent.parent
LOGO_PATH = BASE_DIR / "assets" / "skill_bridge_logo.png"


# ============================================================
# GLOBAL STYLING
# ============================================================

try:
    from utils.styles import apply_global_styles

    apply_global_styles()

except Exception:
    pass


# Additional page-level styling.
# Only CSS styling is used here; no custom HTML cards/elements.

st.markdown(
    f"""
    <style>
        .stApp {{
            background: {BACKGROUND};
        }}

        [data-testid="stSidebar"] {{
            background: linear-gradient(
                180deg,
                #082B52 0%,
                #0B3B70 55%,
                #0E4A83 100%
            );
        }}

        [data-testid="stSidebar"] * {{
            color: white;
        }}

        div.stButton > button {{
            background-color: {CORAL};
            color: white;
            border: none;
            border-radius: 10px;
            min-height: 42px;
            font-weight: 600;
            padding: 0.45rem 1rem;
        }}

        div.stButton > button:hover {{
            background-color: #F26F43;
            color: white;
            border: none;
        }}

        div[data-testid="stDownloadButton"] button {{
            background-color: {CORAL};
            color: white;
            border: none;
            border-radius: 10px;
            font-weight: 600;
        }}

        div[data-testid="stProgress"] > div > div > div > div {{
            background-color: {BLUE};
        }}

        div[data-testid="stMetric"] {{
            background: white;
            border-radius: 14px;
            padding: 14px;
            border: 1px solid #E3EDF8;
        }}

        .block-container {{
            padding-top: 2rem;
            padding-bottom: 3rem;
        }}
    </style>
    """,
    unsafe_allow_html=True,
)


# ============================================================
# DATABASE HELPERS
# ============================================================

def get_student_profile():
    """
    Safely retrieve the logged-in student's profile.

    Returns:
        dict: Student profile or empty dictionary.
    """

    student_id = st.session_state.get("student_id")

    if student_id is None:
        return {}

    try:
        from database.database import get_connection

        connection = get_connection()

        if connection is None:
            return {}

        cursor = connection.cursor()

        cursor.execute(
            """
            SELECT
                id,
                name,
                class_level,
                school,
                target_career,
                experience_level,
                python,
                sql,
                machine_learning,
                data_analysis,
                communication,
                problem_solving
            FROM students
            WHERE id = ?
            """,
            (student_id,),
        )

        row = cursor.fetchone()

        try:
            connection.close()
        except Exception:
            pass

        if row is None:
            return {}

        # sqlite3.Row support
        if hasattr(row, "keys"):
            return dict(row)

        # Tuple fallback
        columns = [
            "id",
            "name",
            "class_level",
            "school",
            "target_career",
            "experience_level",
            "python",
            "sql",
            "machine_learning",
            "data_analysis",
            "communication",
            "problem_solving",
        ]

        return dict(zip(columns, row))

    except Exception:
        return {}


# ============================================================
# SAFE VALUE HELPERS
# ============================================================

def safe_dict(value):
    """Convert None/non-dict values into a safe dictionary."""

    if isinstance(value, dict):
        return value

    return {}


def safe_text(value, default=""):
    """Return clean text without crashing on None."""

    if value is None:
        return default

    text_value = str(value).strip()

    if not text_value:
        return default

    return text_value


def safe_list(value):
    """Return a list safely."""

    if value is None:
        return []

    if isinstance(value, list):
        return value

    if isinstance(value, tuple):
        return list(value)

    if isinstance(value, str):
        if not value.strip():
            return []

        return [value.strip()]

    return []


# ============================================================
# LOAD STUDENT PROFILE
# ============================================================

student_profile = get_student_profile()

# If database profile is unavailable, use session profile safely.
if not student_profile:
    session_profile = st.session_state.get("student_profile")

    if isinstance(session_profile, dict):
        student_profile = session_profile
    else:
        student_profile = {}


student_profile = safe_dict(student_profile)


student_name = safe_text(
    student_profile.get("name"),
    "Student",
)

target_career = safe_text(
    student_profile.get("target_career"),
    "AI / Machine Learning Engineer",
)

experience_level = safe_text(
    student_profile.get("experience_level"),
    "Beginner",
)

class_level = safe_text(
    student_profile.get("class_level"),
    "Class 12",
)

school_name = safe_text(
    student_profile.get("school"),
    "SkillBridge AI Learner",
)


# ============================================================
# SESSION STATE
# ============================================================

if "micro_internship_projects" not in st.session_state:
    st.session_state.micro_internship_projects = []

if "micro_internship_completed" not in st.session_state:
    st.session_state.micro_internship_completed = []

if "micro_internship_generated" not in st.session_state:
    st.session_state.micro_internship_generated = False

if "certificate_bytes" not in st.session_state:
    st.session_state.certificate_bytes = None

if "certificate_id" not in st.session_state:
    st.session_state.certificate_id = None

if "certificate_date" not in st.session_state:
    st.session_state.certificate_date = None


# ============================================================
# FALLBACK PROJECTS
# ============================================================

def fallback_projects():
    """Safe fallback projects if AI generation is unavailable."""

    return [
        {
            "title": "Student Performance Analyzer",
            "description": (
                "Create a small Python-based analysis tool that studies "
                "student performance data and identifies useful patterns."
            ),
            "skills": [
                "Python",
                "Data Analysis",
                "Problem Solving",
            ],
            "deliverable": (
                "A Python program with a short summary of the insights discovered."
            ),
        },
        {
            "title": "Career Recommendation Mini-System",
            "description": (
                "Build a simple rule-based system that recommends suitable "
                "career paths using skills, interests, and experience level."
            ),
            "skills": [
                "Python",
                "Logical Thinking",
                "Communication",
            ],
            "deliverable": (
                "A working recommendation program with sample inputs and outputs."
            ),
        },
        {
            "title": "Machine Learning Starter Project",
            "description": (
                "Develop a beginner-friendly machine learning project using "
                "a small dataset and explain the basic prediction process."
            ),
            "skills": [
                "Machine Learning",
                "Python",
                "Data Analysis",
            ],
            "deliverable": (
                "A completed mini-project with dataset, model, results, and explanation."
            ),
        },
    ]


# ============================================================
# NORMALIZE AI PROJECTS
# ============================================================

def normalize_project(project, index):
    """
    Convert any AI-generated project into a safe dictionary.
    This prevents NoneType .get() errors.
    """

    if not isinstance(project, dict):
        project = {}

    title = safe_text(
        project.get("title"),
        f"Micro-Internship Project {index}",
    )

    description = safe_text(
        project.get("description"),
        "Complete a practical project related to your target career.",
    )

    skills = safe_list(project.get("skills"))

    if not skills:
        skills = [
            "Problem Solving",
            "Practical Skills",
        ]

    clean_skills = []

    for skill in skills:
        if skill is None:
            continue

        skill_text = safe_text(skill)

        if skill_text:
            clean_skills.append(skill_text)

    if not clean_skills:
        clean_skills = [
            "Problem Solving",
            "Practical Skills",
        ]

    deliverable = safe_text(
        project.get("deliverable"),
        "Submit the completed project with a short explanation.",
    )

    return {
        "title": title,
        "description": description,
        "skills": clean_skills,
        "deliverable": deliverable,
    }


# ============================================================
# GENERATE AI PROJECTS
# ============================================================

def generate_projects():
    """
    Generate three micro-internship projects.
    Falls back safely if the AI engine is unavailable.
    """

    generated = None

    # --------------------------------------------------------
    # First attempt: internship engine
    # --------------------------------------------------------

    try:
        from ai.internship_engine import generate_micro_internship_plan

        try:
            generated = generate_micro_internship_plan(
                target_career=target_career,
                experience_level=experience_level,
                student_profile=student_profile,
            )

        except TypeError:
            try:
                generated = generate_micro_internship_plan(
                    target_career,
                    experience_level,
                    student_profile,
                )

            except TypeError:
                generated = generate_micro_internship_plan(
                    target_career,
                    experience_level,
                )

    except Exception:
        generated = None

    # --------------------------------------------------------
    # Second attempt: Gemini module
    # --------------------------------------------------------

    if generated is None:

        try:
            from ai.gemini import generate_micro_internship_plan

            try:
                generated = generate_micro_internship_plan(
                    target_career=target_career,
                    experience_level=experience_level,
                    student_profile=student_profile,
                )

            except TypeError:

                try:
                    generated = generate_micro_internship_plan(
                        target_career,
                        experience_level,
                        student_profile,
                    )

                except TypeError:
                    generated = generate_micro_internship_plan(
                        target_career,
                        experience_level,
                    )

        except Exception:
            generated = None

    # --------------------------------------------------------
    # Safely interpret AI result
    # --------------------------------------------------------

    if isinstance(generated, dict):

        possible_projects = generated.get("projects")

        if possible_projects is None:
            possible_projects = generated.get("tasks")

        if possible_projects is None:
            possible_projects = generated.get("micro_internships")

        if possible_projects is None:
            possible_projects = []

    elif isinstance(generated, list):

        possible_projects = generated

    else:

        possible_projects = []

    # --------------------------------------------------------
    # If AI result is unusable, use fallback
    # --------------------------------------------------------

    if not possible_projects:
        possible_projects = fallback_projects()

    normalized = []

    for index, project in enumerate(
        possible_projects[:TOTAL_PROJECTS],
        start=1,
    ):
        normalized.append(
            normalize_project(project, index)
        )

    # Ensure exactly 3 projects.
    fallback = fallback_projects()

    while len(normalized) < TOTAL_PROJECTS:

        position = len(normalized)

        normalized.append(
            normalize_project(
                fallback[position],
                position + 1,
            )
        )

    return normalized[:TOTAL_PROJECTS]


# ============================================================
# CERTIFICATE GENERATOR
# ============================================================

def create_certificate():
    """
    Generate a completion certificate as a PDF in memory.
    """

    try:
        from reportlab.lib.pagesizes import A4, landscape
        from reportlab.pdfgen import canvas
        from reportlab.lib import colors
        from reportlab.lib.utils import ImageReader
    except Exception:
        return None, None, None

    try:
        buffer = BytesIO()

        page_width, page_height = landscape(A4)

        pdf = canvas.Canvas(
            buffer,
            pagesize=(page_width, page_height),
        )

        # ----------------------------------------------------
        # Background
        # ----------------------------------------------------

        pdf.setFillColor(colors.HexColor("#F3F8FF"))
        pdf.rect(
            0,
            0,
            page_width,
            page_height,
            fill=1,
            stroke=0,
        )

        # ----------------------------------------------------
        # Outer borders
        # ----------------------------------------------------

        pdf.setStrokeColor(colors.HexColor("#2563EB"))
        pdf.setLineWidth(4)

        pdf.rect(
            25,
            25,
            page_width - 50,
            page_height - 50,
            fill=0,
            stroke=1,
        )

        pdf.setStrokeColor(colors.HexColor("#FF7F50"))
        pdf.setLineWidth(2)

        pdf.rect(
            38,
            38,
            page_width - 76,
            page_height - 76,
            fill=0,
            stroke=1,
        )

        # ----------------------------------------------------
        # Logo
        # ----------------------------------------------------

        if LOGO_PATH.exists():

            try:
                logo = ImageReader(str(LOGO_PATH))

                pdf.drawImage(
                    logo,
                    page_width / 2 - 45,
                    page_height - 105,
                    width=90,
                    height=55,
                    preserveAspectRatio=True,
                    mask="auto",
                )

            except Exception:
                pass

        # ----------------------------------------------------
        # Title
        # ----------------------------------------------------

        pdf.setFillColor(colors.HexColor("#082B52"))

        pdf.setFont(
            "Helvetica-Bold",
            26,
        )

        pdf.drawCentredString(
            page_width / 2,
            page_height - 145,
            "SKILLBRIDGE AI",
        )

        pdf.setFillColor(colors.HexColor("#FF7F50"))

        pdf.setFont(
            "Helvetica-Bold",
            18,
        )

        pdf.drawCentredString(
            page_width / 2,
            page_height - 175,
            "MICRO-INTERNSHIP COMPLETION",
        )

        # ----------------------------------------------------
        # Certificate statement
        # ----------------------------------------------------

        pdf.setFillColor(colors.HexColor("#17324D"))

        pdf.setFont(
            "Helvetica",
            13,
        )

        pdf.drawCentredString(
            page_width / 2,
            page_height - 215,
            "This certificate is proudly presented to",
        )

        # ----------------------------------------------------
        # Student name
        # ----------------------------------------------------

        pdf.setFillColor(colors.HexColor("#082B52"))

        pdf.setFont(
            "Helvetica-Bold",
            28,
        )

        pdf.drawCentredString(
            page_width / 2,
            page_height - 255,
            student_name,
        )

        # ----------------------------------------------------
        # Main achievement
        # ----------------------------------------------------

        pdf.setFillColor(colors.HexColor("#17324D"))

        pdf.setFont(
            "Helvetica",
            12,
        )

        pdf.drawCentredString(
            page_width / 2,
            page_height - 290,
            "for successfully completing all three practical",
        )

        pdf.drawCentredString(
            page_width / 2,
            page_height - 310,
            "Micro-Internship projects on SkillBridge AI.",
        )

        # ----------------------------------------------------
        # Career
        # ----------------------------------------------------

        pdf.setFillColor(colors.HexColor("#2563EB"))

        pdf.setFont(
            "Helvetica-Bold",
            13,
        )

        pdf.drawCentredString(
            page_width / 2,
            page_height - 345,
            f"Career Focus: {target_career}",
        )

        # ----------------------------------------------------
        # Motivation
        # ----------------------------------------------------

        pdf.setFillColor(colors.HexColor("#FF7F50"))

        pdf.setFont(
            "Helvetica-BoldOblique",
            14,
        )

        pdf.drawCentredString(
            page_width / 2,
            145,
            "Learn  •  Practise  •  Build  •  Improve  •  Achieve",
        )

        # ----------------------------------------------------
        # Certificate information
        # ----------------------------------------------------

        certificate_id = (
            st.session_state.get("certificate_id")
            or f"SBAI-{uuid4().hex[:8].upper()}"
        )

        certificate_date = (
            st.session_state.get("certificate_date")
            or datetime.now().strftime("%d %B %Y")
        )

        pdf.setFillColor(colors.HexColor("#64748B"))

        pdf.setFont(
            "Helvetica",
            10,
        )

        pdf.drawString(
            65,
            72,
            f"Certificate ID: {certificate_id}",
        )

        pdf.drawRightString(
            page_width - 65,
            72,
            f"Date: {certificate_date}",
        )

        # ----------------------------------------------------
        # Footer
        # ----------------------------------------------------

        pdf.setFillColor(colors.HexColor("#082B52"))

        pdf.setFont(
            "Helvetica-Bold",
            10,
        )

        pdf.drawCentredString(
            page_width / 2,
            55,
            "SkillBridge AI  •  Learn. Practise. Build. Grow.",
        )

        pdf.save()

        buffer.seek(0)

        return (
            buffer.getvalue(),
            certificate_id,
            certificate_date,
        )

    except Exception:
        return None, None, None


# ============================================================
# SIDEBAR
# ============================================================

with st.sidebar:

    if LOGO_PATH.exists():

        try:
            st.image(
                str(LOGO_PATH),
                width=155,
            )
        except Exception:
            pass

    st.markdown("### SkillBridge AI")

    st.markdown("---")

    st.markdown("**Student**")
    st.write(student_name)

    st.markdown("**Class**")
    st.write(class_level)

    st.markdown("**Experience**")
    st.write(experience_level)

    st.markdown("**Career Goal**")
    st.write(target_career)

    st.markdown("---")

    completed_count = len(
        st.session_state.micro_internship_completed
    )

    progress_value = min(
        completed_count / TOTAL_PROJECTS,
        1.0,
    )

    st.markdown("**Internship Progress**")

    st.progress(progress_value)

    st.caption(
        f"{completed_count} of {TOTAL_PROJECTS} projects completed"
    )


# ============================================================
# PAGE HEADER
# ============================================================

st.title("🚀 Micro-Internship")

st.subheader(
    "Turn your skills into practical experience."
)

st.write(
    "Complete short, career-focused projects designed around "
    f"your goal of becoming a **{target_career}**."
)

st.write("")


# ============================================================
# PROFILE SUMMARY
# ============================================================

profile_col1, profile_col2, profile_col3 = st.columns(3)

with profile_col1:

    st.metric(
        "Student",
        student_name,
    )

with profile_col2:

    st.metric(
        "Career Focus",
        target_career,
    )

with profile_col3:

    st.metric(
        "Experience",
        experience_level,
    )


st.write("")


# ============================================================
# INTRODUCTION CARD
# ============================================================

with st.container(border=True):

    st.subheader("🌟 Your Practical Learning Journey")

    st.write(
        "A micro-internship is a chance to practise what you have learned "
        "through small, realistic projects. Each project focuses on "
        "building confidence, problem-solving ability, and portfolio-ready work."
    )

    st.info(
        "Complete all 3 projects to unlock your SkillBridge AI "
        "Micro-Internship Completion Certificate."
    )


# ============================================================
# GENERATE PROJECTS
# ============================================================

st.write("")

generate_col1, generate_col2, generate_col3 = st.columns(
    [1, 2, 1]
)

with generate_col2:

    if st.button(
        "✨ Generate My Micro-Internship",
        use_container_width=True,
    ):

        with st.spinner(
            "Creating practical projects for your career goal..."
        ):

            projects = generate_projects()

        st.session_state.micro_internship_projects = projects
        st.session_state.micro_internship_completed = []
        st.session_state.micro_internship_generated = True
        st.session_state.certificate_bytes = None
        st.session_state.certificate_id = None
        st.session_state.certificate_date = None

        st.success(
            "Your 3 micro-internship projects are ready!"
        )

        st.rerun()


# ============================================================
# PROJECT DATA
# ============================================================

projects = st.session_state.get(
    "micro_internship_projects",
)

if not isinstance(projects, list):
    projects = []


# ============================================================
# PROJECT SECTION
# ============================================================

if projects:

    st.write("")

    st.header("🧩 Your Micro-Internship Projects")

    st.caption(
        "Work through each project step by step. "
        "Mark a project complete only after finishing its deliverable."
    )

    st.write("")

    for index, raw_project in enumerate(
        projects[:TOTAL_PROJECTS],
        start=1,
    ):

        project = normalize_project(
            raw_project,
            index,
        )

        title = project["title"]
        description = project["description"]
        skills = project["skills"]
        deliverable = project["deliverable"]

        project_key = f"project_{index}"

        is_completed = (
            index
            in st.session_state.micro_internship_completed
        )

        with st.container(border=True):

            header_col1, header_col2 = st.columns(
                [4, 1]
            )

            with header_col1:

                if is_completed:

                    st.subheader(
                        f"✅ Project {index}: {title}"
                    )

                else:

                    st.subheader(
                        f"📌 Project {index}: {title}"
                    )

            with header_col2:

                if is_completed:

                    st.success("Completed")

                else:

                    st.info(f"{index} / {TOTAL_PROJECTS}")

            st.write(description)

            st.markdown("**Skills to Practise**")

            skill_text = "  •  ".join(
                [
                    safe_text(skill)
                    for skill in skills
                    if safe_text(skill)
                ]
            )

            if skill_text:
                st.write(skill_text)
            else:
                st.write("Practical skills")

            st.markdown("**Expected Deliverable**")

            st.write(deliverable)

            st.write("")

            if is_completed:

                st.success(
                    "Great work! This project has been marked complete."
                )

            else:

                if st.button(
                    f"Mark Project {index} as Complete",
                    key=project_key,
                    use_container_width=True,
                ):

                    if (
                        index
                        not in st.session_state.micro_internship_completed
                    ):

                        st.session_state.micro_internship_completed.append(
                            index
                        )

                    st.rerun()

        st.write("")


# ============================================================
# PROGRESS SECTION
# ============================================================

completed_projects = st.session_state.get(
    "micro_internship_completed",
)

if not isinstance(completed_projects, list):
    completed_projects = []


completed_count = len(completed_projects)

progress_value = min(
    completed_count / TOTAL_PROJECTS,
    1.0,
)


if projects:

    st.header("📊 Internship Progress")

    progress_col1, progress_col2 = st.columns(
        [3, 1]
    )

    with progress_col1:

        st.progress(
            progress_value
        )

    with progress_col2:

        st.metric(
            "Completed",
            f"{completed_count}/{TOTAL_PROJECTS}",
        )


# ============================================================
# CERTIFICATE SECTION
# ============================================================

if completed_count >= TOTAL_PROJECTS:

    st.write("")

    st.header("🏆 Completion Certificate")

    with st.container(border=True):

        st.success(
            "Congratulations! You have successfully completed "
            "all three Micro-Internship projects."
        )

        st.write(
            f"Well done, **{student_name}**! "
            "Your practical learning journey has reached an important milestone."
        )

        if st.session_state.certificate_bytes is None:

            with st.spinner(
                "Preparing your completion certificate..."
            ):

                certificate_data, certificate_id, certificate_date = (
                    create_certificate()
                )

            if certificate_data:

                st.session_state.certificate_bytes = (
                    certificate_data
                )

                st.session_state.certificate_id = (
                    certificate_id
                )

                st.session_state.certificate_date = (
                    certificate_date
                )

        certificate_data = st.session_state.get(
            "certificate_bytes"
        )

        certificate_id = st.session_state.get(
            "certificate_id"
        )

        if certificate_data:

            st.info(
                f"Certificate ID: {certificate_id}"
            )

            st.download_button(
                label="🎓 Download Completion Certificate",
                data=certificate_data,
                file_name=(
                    f"SkillBridge_AI_Certificate_"
                    f"{student_name.replace(' ', '_')}.pdf"
                ),
                mime="application/pdf",
                use_container_width=True,
            )

        else:

            st.warning(
                "The certificate could not be generated. "
                "Please make sure ReportLab is installed."
            )


# ============================================================
# MOTIVATION SECTION
# ============================================================

st.write("")

with st.container(border=True):

    st.subheader("💡 Keep Building")

    st.write(
        "Every small project you complete becomes evidence of what "
        "you can actually build."
    )

    st.write(
        "**Learn → Practise → Build → Improve → Achieve**"
    )

    st.caption(
        "Your skills grow when you turn knowledge into action."
    )