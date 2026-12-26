
import html
import streamlit as st
from pathlib import Path


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="Skill Gap | SkillBridge AI",
    page_icon=":material/analytics:",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ============================================================
# PATHS
# ============================================================

BASE_DIR = Path(__file__).resolve().parent.parent
ASSETS_DIR = BASE_DIR / "assets"


# ============================================================
# OPTIONAL AI IMPORTS
# ============================================================

try:
    from ai.skill_engine import analyze_skill_gap
except Exception:
    analyze_skill_gap = None

try:
    from ai.gemini import generate_skill_gap_analysis
except Exception:
    generate_skill_gap_analysis = None


# ============================================================
# GLOBAL PAGE STYLING
# ============================================================

st.markdown(
    """
    <style>
    .stApp {
        background: linear-gradient(
            180deg,
            #f7fbff 0%,
            #f4f8fc 48%,
            #eef6fb 100%
        );
    }

    .block-container {
        max-width: 1500px;
        padding: 1.35rem 1.6rem 3rem 1.6rem;
    }

    p {
        color: #475569;
    }

    .stCaption {
        color: #64748b !important;
    }

    h1, h2 {
        color: #123b6d !important;
        font-weight: 850 !important;
    }

    h3 {
        color: #087e8b !important;
        font-weight: 800 !important;
    }

    .section-label {
        display: inline-block;
        color: #087e8b;
        background: #e5f7f7;
        border: 1px solid #c7ecec;
        border-radius: 999px;
        padding: 0.32rem 0.75rem;
        font-size: 0.72rem;
        font-weight: 850;
        letter-spacing: 1.25px;
        margin-bottom: 0.55rem;
    }

    .hero-text {
        color: #526274;
        font-size: 1rem;
        line-height: 1.7;
        max-width: 920px;
    }

    .hero-text strong {
        color: #123b6d;
        font-weight: 800;
    }

    [data-testid="stVerticalBlockBorderWrapper"] {
        background: rgba(255, 255, 255, 0.96);
        border: 1px solid #dce8f2;
        border-radius: 18px;
        box-shadow: 0 7px 24px rgba(18, 59, 109, 0.065);
        padding: 0.2rem;
    }

    .summary-icon {
        font-size: 1.35rem;
        margin-bottom: 0.15rem;
    }

    .summary-label {
        color: #64748b;
        font-size: 0.79rem;
        font-weight: 750;
        margin-bottom: 0.12rem;
    }

    .summary-value {
        color: #123b6d;
        font-size: 1.6rem;
        font-weight: 850;
        line-height: 1.15;
    }

    .summary-description {
        color: #718096;
        font-size: 0.78rem;
        line-height: 1.45;
        margin-top: 0.2rem;
    }

    .section-description {
        color: #64748b;
        font-size: 0.91rem;
        line-height: 1.6;
    }

    .bridge-number {
        color: #087e8b;
        font-size: 0.73rem;
        font-weight: 850;
        letter-spacing: 1px;
    }

    .bridge-title {
        color: #123b6d;
        font-size: 1.08rem;
        font-weight: 850;
        margin-top: 0.18rem;
    }

    .bridge-text {
        color: #64748b;
        font-size: 0.84rem;
        line-height: 1.55;
        margin-top: 0.25rem;
    }

    .skill-title {
        color: #123b6d;
        font-size: 1.08rem;
        font-weight: 850;
    }

    .skill-description {
        color: #64748b;
        font-size: 0.86rem;
        line-height: 1.55;
    }

    .priority-high,
    .priority-medium,
    .priority-low {
        display: inline-block;
        border-radius: 999px;
        padding: 0.3rem 0.65rem;
        font-weight: 850;
        font-size: 0.72rem;
    }

    .priority-high {
        color: #b42318;
        background: #fff0ef;
        border: 1px solid #ffd4d0;
    }

    .priority-medium {
        color: #b45309;
        background: #fff7e8;
        border: 1px solid #ffe2ae;
    }

    .priority-low {
        color: #18794e;
        background: #ecfdf3;
        border: 1px solid #c9f0d9;
    }

    .ai-header {
        color: #123b6d;
        font-size: 1.28rem;
        font-weight: 850;
    }

    .ai-highlight,
    .teal-text {
        color: #087e8b;
        font-weight: 850;
    }

    .ai-subtitle {
        color: #64748b;
        font-size: 0.9rem;
        line-height: 1.65;
    }

    .ai-note {
        color: #526274;
        background: #f3f9fc;
        border: 1px solid #dcecf3;
        border-radius: 12px;
        padding: 0.75rem 0.9rem;
        font-size: 0.84rem;
        line-height: 1.55;
    }

    .important-text {
        color: #123b6d;
        font-weight: 850;
    }

    [data-testid="stMetricLabel"] {
        color: #64748b !important;
        font-weight: 700 !important;
        font-size: 0.78rem !important;
    }

    [data-testid="stMetricValue"] {
        color: #123b6d !important;
        font-weight: 850 !important;
    }

    [data-testid="stProgressBar"] > div {
        background-color: #e4edf4 !important;
        border-radius: 999px !important;
    }

    [data-testid="stProgressBar"] > div > div {
        background-color: #087e8b !important;
        border-radius: 999px !important;
    }

    .stButton > button {
        background: #ff7f50 !important;
        color: #ffffff !important;
        border: 1px solid #ff7f50 !important;
        border-radius: 11px !important;
        min-height: 44px;
        padding: 0.45rem 1rem !important;
        font-weight: 800 !important;
        box-shadow: 0 4px 10px rgba(255, 127, 80, 0.16);
    }

    .stButton > button:hover {
        background: #f26b3f !important;
        border-color: #f26b3f !important;
        color: #ffffff !important;
    }

    [data-testid="stAlert"] {
        border-radius: 13px !important;
    }

    hr {
        border-color: #dce7f0 !important;
    }

    @media (max-width: 900px) {
        .block-container {
            padding-left: 1rem;
            padding-right: 1rem;
        }

        h1 {
            font-size: 2rem !important;
        }
    }
    </style>
    """,
    unsafe_allow_html=True,
)


# ============================================================
# SAFE VALUE HELPERS
# ============================================================

def safe_score(value, default=0):
    try:
        return max(0, min(100, float(value)))
    except (TypeError, ValueError):
        return float(default)


def safe_text(value, default=""):
    if value is None:
        return default
    return str(value).strip() or default


# ============================================================
# LOAD STUDENT PROFILE
# ============================================================

# First try the complete saved profile.
saved_profile = st.session_state.get("student_profile", {})

if not isinstance(saved_profile, dict):
    saved_profile = {}

# Recover values from individual session-state keys as well.
# This supports the earlier Assessment page structure.

profile = {
    "id": (
        saved_profile.get("id")
        or st.session_state.get("student_id")
    ),

    "name": (
        saved_profile.get("name")
        or st.session_state.get("student_name")
        or ""
    ),

    "class_level": (
        saved_profile.get("class_level")
        or st.session_state.get("class_level")
        or ""
    ),

    "school": (
        saved_profile.get("school")
        or st.session_state.get("school")
        or ""
    ),

    "target_career": (
        saved_profile.get("target_career")
        or st.session_state.get("target_career")
        or ""
    ),

    "experience_level": (
        saved_profile.get("experience_level")
        or st.session_state.get("experience_level")
        or "Beginner"
    ),

    "python": (
        saved_profile.get("python")
        if saved_profile.get("python") is not None
        else st.session_state.get("python_score", 0)
    ),

    "sql": (
        saved_profile.get("sql")
        if saved_profile.get("sql") is not None
        else st.session_state.get("sql_score", 0)
    ),

    "machine_learning": (
        saved_profile.get("machine_learning")
        if saved_profile.get("machine_learning") is not None
        else st.session_state.get("ml_score", 0)
    ),

    "data_analysis": (
        saved_profile.get("data_analysis")
        if saved_profile.get("data_analysis") is not None
        else st.session_state.get("data_score", 0)
    ),

    "communication": (
        saved_profile.get("communication")
        if saved_profile.get("communication") is not None
        else st.session_state.get("communication_score", 0)
    ),

    "problem_solving": (
        saved_profile.get("problem_solving")
        if saved_profile.get("problem_solving") is not None
        else st.session_state.get("problem_solving_score", 0)
    ),
}

student_id = profile["id"]

student_name = safe_text(profile["name"], "Student")

target_career = safe_text(
    profile["target_career"],
    "AI / Machine Learning Engineer",
)

assessment_completed = st.session_state.get(
    "assessment_completed",
    False,
)

# Also accept a valid saved profile as evidence that the assessment
# has been completed, even if the completion flag is missing.
has_saved_profile = bool(
    profile["name"]
    and profile["target_career"]
)

if not assessment_completed and not has_saved_profile:
    st.warning(
        "Please complete and save your Student Assessment first."
    )
    st.stop()

# Do not silently analyse an empty/default profile.
if not profile["name"]:
    st.warning(
        "Your assessment profile is incomplete. "
        "Please return to Assessment and save it again."
    )
    st.stop()


# ============================================================
# CURRENT SKILLS
# ============================================================

current_skills = {
    "Python": safe_score(profile["python"]),
    "SQL": safe_score(profile["sql"]),
    "Machine Learning": safe_score(profile["machine_learning"]),
    "Data Analysis": safe_score(profile["data_analysis"]),
    "Communication": safe_score(profile["communication"]),
    "Problem Solving": safe_score(profile["problem_solving"]),
}


# ============================================================
# HEADER
# ============================================================

st.markdown(
    '<div class="section-label">Career Intelligence</div>',
    unsafe_allow_html=True,
)

st.title("📊 Personalized Skill Gap Analysis")

safe_student_name = html.escape(student_name)
safe_target_career = html.escape(target_career)

st.markdown(
    f"""
    <div class="hero-text">
        Hello <strong>{safe_student_name}</strong>!
        Your current skills are being compared with the
        capabilities required for <strong>{safe_target_career}</strong>.
    </div>
    """,
    unsafe_allow_html=True,
)

st.write("")


# ============================================================
# ANALYZE SKILL GAP
# ============================================================

skill_gap_results = []

if analyze_skill_gap is not None:
    try:
        skill_gap_results = analyze_skill_gap(
            current_skills=current_skills,
            target_career=target_career,
        )

    except TypeError:
        try:
            skill_gap_results = analyze_skill_gap(
                current_skills,
                target_career,
            )
        except Exception:
            skill_gap_results = []

    except Exception:
        skill_gap_results = []


if isinstance(skill_gap_results, dict):
    skill_gap_results = (
        skill_gap_results.get("skill_gaps")
        or skill_gap_results.get("gaps")
        or skill_gap_results.get("results")
        or []
    )

if not isinstance(skill_gap_results, list):
    skill_gap_results = []


# ============================================================
# NORMALIZE RESULTS
# ============================================================

normalized_gaps = []

for item in skill_gap_results:
    if not isinstance(item, dict):
        continue

    skill = safe_text(
        item.get("skill") or item.get("name"),
        "Skill",
    )

    current = safe_score(
        item.get("current", 0)
    )

    required = safe_score(
        item.get("required", 0)
    )

    gap = safe_score(
        item.get("gap", max(required - current, 0))
    )

    priority = safe_text(
        item.get("priority"),
        "",
    ).capitalize()

    if priority not in ("High", "Medium", "Low"):
        priority = (
            "High" if gap >= 25
            else "Medium" if gap >= 10
            else "Low"
        )

    normalized_gaps.append({
        "skill": skill,
        "current": current,
        "required": required,
        "gap": gap,
        "priority": priority,
    })


# ============================================================
# FALLBACK SKILL REQUIREMENTS
# ============================================================

if not normalized_gaps:

    fallback_required = {
        "Python": 85,
        "SQL": 75,
        "Machine Learning": 85,
        "Data Analysis": 80,
        "Communication": 75,
        "Problem Solving": 80,
    }

    for skill, current in current_skills.items():

        required = fallback_required.get(skill, 75)
        gap = max(required - current, 0)

        priority = (
            "High" if gap >= 25
            else "Medium" if gap >= 10
            else "Low"
        )

        normalized_gaps.append({
            "skill": skill,
            "current": current,
            "required": required,
            "gap": gap,
            "priority": priority,
        })


# ============================================================
# SUMMARY VALUES
# ============================================================

total_current = sum(
    item["current"] for item in normalized_gaps
)

total_required = sum(
    item["required"] for item in normalized_gaps
)

total_gap = sum(
    item["gap"] for item in normalized_gaps
)

high_priority = sum(
    item["priority"] == "High"
    for item in normalized_gaps
)

medium_priority = sum(
    item["priority"] == "Medium"
    for item in normalized_gaps
)

low_priority = sum(
    item["priority"] == "Low"
    for item in normalized_gaps
)

readiness = (
    total_current / total_required * 100
    if total_required > 0
    else 0
)

readiness = max(0, min(readiness, 100))


# ============================================================
# CAREER READINESS SNAPSHOT
# ============================================================

st.subheader("Your Career Readiness Snapshot")

st.caption(
    "A quick overview of your current capability, skill gaps "
    "and areas that need the most attention."
)

summary1, summary2, summary3, summary4 = st.columns(4)

with summary1:
    with st.container(border=True):
        st.markdown('<div class="summary-icon">🎯</div>', unsafe_allow_html=True)
        st.markdown('<div class="summary-label">CAREER READINESS</div>', unsafe_allow_html=True)
        st.markdown(
            f'<div class="summary-value">{readiness:.0f}%</div>',
            unsafe_allow_html=True,
        )
        st.progress(readiness / 100)

with summary2:
    with st.container(border=True):
        st.markdown('<div class="summary-icon">📊</div>', unsafe_allow_html=True)
        st.markdown('<div class="summary-label">TOTAL SKILL GAP</div>', unsafe_allow_html=True)
        st.markdown(
            f'<div class="summary-value">{total_gap:.0f} pts</div>',
            unsafe_allow_html=True,
        )
        st.markdown(
            '<div class="summary-description">Lower gap means less additional development is needed.</div>',
            unsafe_allow_html=True,
        )

with summary3:
    with st.container(border=True):
        st.markdown('<div class="summary-icon">🔴</div>', unsafe_allow_html=True)
        st.markdown('<div class="summary-label">HIGH PRIORITY</div>', unsafe_allow_html=True)
        st.markdown(
            f'<div class="summary-value">{high_priority}</div>',
            unsafe_allow_html=True,
        )
        st.markdown(
            '<div class="summary-description">Skills requiring immediate attention.</div>',
            unsafe_allow_html=True,
        )

with summary4:
    with st.container(border=True):
        st.markdown('<div class="summary-icon">💡</div>', unsafe_allow_html=True)
        st.markdown('<div class="summary-label">SKILLS ANALYZED</div>', unsafe_allow_html=True)
        st.markdown(
            f'<div class="summary-value">{len(normalized_gaps)}</div>',
            unsafe_allow_html=True,
        )
        st.markdown(
            f'<div class="summary-description">{safe_target_career}</div>',
            unsafe_allow_html=True,
        )


# ============================================================
# SKILL GAP BRIDGE
# ============================================================

st.write("")

with st.container(border=True):

    st.subheader("🌉 Your Skill Gap Bridge")

    st.markdown(
        '<div class="section-description">'
        'Move from understanding your current capabilities '
        'to building the skills needed for your career goal.'
        '</div>',
        unsafe_allow_html=True,
    )

    st.write("")

    bridge1, bridge2, bridge3 = st.columns(3)

    with bridge1:
        st.markdown('<div class="bridge-number">STEP 01</div>', unsafe_allow_html=True)
        st.markdown('<div class="bridge-title">🧑‍🎓 Understand</div>', unsafe_allow_html=True)
        st.markdown(
            '<div class="bridge-text">Identify your current strengths, knowledge and existing capabilities.</div>',
            unsafe_allow_html=True,
        )

    with bridge2:
        st.markdown('<div class="bridge-number">STEP 02</div>', unsafe_allow_html=True)
        st.markdown('<div class="bridge-title">🎯 Bridge</div>', unsafe_allow_html=True)
        st.markdown(
            '<div class="bridge-text">Prioritize the skills where the difference between current and required levels is greatest.</div>',
            unsafe_allow_html=True,
        )

    with bridge3:
        st.markdown('<div class="bridge-number">STEP 03</div>', unsafe_allow_html=True)
        st.markdown('<div class="bridge-title">🚀 Build</div>', unsafe_allow_html=True)
        st.markdown(
            '<div class="bridge-text">Learn, practice and apply your skills through projects and real-world experiences.</div>',
            unsafe_allow_html=True,
        )


# ============================================================
# DETAILED SKILL ANALYSIS
# ============================================================

st.write("")
st.subheader("🔎 Detailed Skill Analysis")

st.markdown(
    '<div class="section-description">'
    'Compare your current level with the expected level '
    'for your selected career path.'
    '</div>',
    unsafe_allow_html=True,
)

st.write("")

for item in normalized_gaps:

    skill = html.escape(item["skill"])
    current = item["current"]
    required = item["required"]
    gap = item["gap"]
    priority = item["priority"]

    with st.container(border=True):

        top_left, top_right = st.columns([3.5, 1])

        with top_left:
            st.markdown(
                f'<div class="skill-title">{skill}</div>',
                unsafe_allow_html=True,
            )

        with top_right:

            if priority == "High":
                badge_class = "priority-high"
                badge_text = "🔴 HIGH PRIORITY"
            elif priority == "Medium":
                badge_class = "priority-medium"
                badge_text = "🟠 MEDIUM PRIORITY"
            else:
                badge_class = "priority-low"
                badge_text = "🟢 LOW PRIORITY"

            st.markdown(
                f'<div class="{badge_class}">{badge_text}</div>',
                unsafe_allow_html=True,
            )

        st.write("")

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric("Current Level", f"{current:.0f}/100")

        with col2:
            st.metric("Required Level", f"{required:.0f}/100")

        with col3:
            st.metric("Skill Gap", f"{gap:.0f} pts")

        st.markdown(
            '<div class="skill-description"><strong>Current capability</strong></div>',
            unsafe_allow_html=True,
        )

        st.progress(current / 100)

        st.caption(
            f"Current {current:.0f}/100  •  "
            f"Required {required:.0f}/100  •  "
            f"Gap {gap:.0f} points"
        )


# ============================================================
# GEMINI AI PERSONALIZED ANALYSIS
# ============================================================

st.write("")

with st.container(border=True):

    st.markdown(
        '<div class="ai-header">✨ Gemini AI '
        '<span class="ai-highlight">Personalized Skill Analysis</span>'
        '</div>',
        unsafe_allow_html=True,
    )

    st.markdown(
        '<div class="ai-subtitle">'
        'Use Gemini to interpret your skill gaps and create '
        'a personalized improvement strategy based on your career goal.'
        '</div>',
        unsafe_allow_html=True,
    )

    st.write("")

    ai_col1, ai_col2 = st.columns([3.5, 1])

    with ai_col1:
        st.markdown(
            '<div class="ai-note">'
            '<strong>How Gemini helps:</strong><br>'
            'Your assessment profile, current skills and calculated '
            'skill gaps are provided to Gemini for a personalized analysis.'
            '</div>',
            unsafe_allow_html=True,
        )

    with ai_col2:
        generate_ai = st.button(
            "✨ Analyze With Gemini",
            use_container_width=True,
            type="primary",
            key="skill_gap_gemini_button",
        )

    if generate_ai:

        if generate_skill_gap_analysis is None:
            st.error(
                "Gemini Skill Gap Analysis is not available in ai/gemini.py."
            )

        else:

            with st.spinner(
                "Gemini is analyzing your personalized skill gaps..."
            ):

                try:

                    try:
                        analysis = generate_skill_gap_analysis(
                            student_name=student_name,
                            target_career=target_career,
                            current_skills=current_skills,
                            skill_gaps=normalized_gaps,
                        )

                    except TypeError:
                        analysis = generate_skill_gap_analysis(
                            student_name,
                            target_career,
                            current_skills,
                            normalized_gaps,
                        )

                    if not analysis:
                        raise RuntimeError(
                            "Gemini returned an empty analysis."
                        )

                    st.session_state["skill_gap_ai_analysis"] = analysis

                except Exception as error:
                    st.error(
                        "Gemini analysis could not be generated."
                    )
                    st.caption(str(error))


# ============================================================
# DISPLAY AI ANALYSIS
# ============================================================

ai_analysis = st.session_state.get(
    "skill_gap_ai_analysis",
    "",
)

if ai_analysis:

    st.write("")

    with st.container(border=True):

        st.subheader("🧠 Your Personalized Gemini Analysis")

        if isinstance(ai_analysis, str):
            st.markdown(ai_analysis)
        else:
            st.write(ai_analysis)


# ============================================================
# PRIORITY PLAN
# ============================================================

st.write("")

with st.container(border=True):

    st.subheader("📌 Recommended Focus Order")

    st.markdown(
        '<div class="section-description">'
        'Start with the skills showing the largest gaps and gradually '
        'build toward your career requirements.'
        '</div>',
        unsafe_allow_html=True,
    )

    st.write("")

    sorted_gaps = sorted(
        normalized_gaps,
        key=lambda item: item["gap"],
        reverse=True,
    )

    for index, item in enumerate(sorted_gaps[:5], start=1):

        if item["priority"] == "High":
            priority_icon = "🔴"
        elif item["priority"] == "Medium":
            priority_icon = "🟠"
        else:
            priority_icon = "🟢"

        left, middle, right = st.columns([0.6, 3, 1])

        with left:
            st.markdown(
                f'<div class="important-text">{index:02d}</div>',
                unsafe_allow_html=True,
            )

        with middle:
            st.markdown(
                f'<div class="important-text">'
                f'{priority_icon} {html.escape(item["skill"])}'
                f'</div>',
                unsafe_allow_html=True,
            )

            st.caption(
                f"Current {item['current']:.0f}/100  →  "
                f"Required {item['required']:.0f}/100"
            )

        with right:
            st.markdown(
                f'<div class="teal-text">{item["gap"]:.0f} pts</div>',
                unsafe_allow_html=True,
            )


# ============================================================
# NEXT STEP - ROADMAP
# ============================================================

st.write("")

with st.container(border=True):

    next_left, next_right = st.columns([3.5, 1])

    with next_left:

        st.subheader("🚀 Turn Your Skill Gaps Into Progress")

        st.markdown(
            '<div class="section-description">'
            'Your skill-gap analysis is the foundation for your personalized '
            'career roadmap. Continue your journey by turning these gaps '
            'into actionable goals.'
            '</div>',
            unsafe_allow_html=True,
        )

    with next_right:

        if st.button(
            "Open My Roadmap →",
            use_container_width=True,
            type="primary",
            key="skill_gap_open_roadmap",
        ):

            st.switch_page("pages/5_Roadmap.py")


# ============================================================
# FOOTER
# ============================================================

st.write("")
st.divider()

st.caption(
    "SkillBridge AI • Assess • Analyze • Learn • Build • Progress"
)
