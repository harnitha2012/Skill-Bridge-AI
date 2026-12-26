import json
import streamlit as st

from utils.styles import apply_global_styles, render_footer
from modules.interview_engine import InterviewEngine


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="Interview Simulator | SkillBridge AI",
    page_icon="🎤",
    layout="wide",
    initial_sidebar_state="expanded",
)

apply_global_styles()


# ============================================================
# PAGE STYLING
# ============================================================

st.markdown(
    """
    <style>
    .stApp {
        background: linear-gradient(135deg, #f7fbff 0%, #eef6ff 50%, #f9fcff 100%);
    }
    .block-container {
        padding-top: 2rem;
        padding-bottom: 2.5rem;
        max-width: 1400px;
    }
    .interview-title {
        color: #123B63;
        font-size: 2.5rem;
        font-weight: 800;
        line-height: 1.2;
        margin-bottom: .35rem;
    }
    .interview-subtitle {
        color: #5F6F7F;
        font-size: 1rem;
        line-height: 1.65;
        margin-bottom: 1.2rem;
    }
    .section-title {
        color: #123B63;
        font-size: 1.4rem;
        font-weight: 800;
        margin: .7rem 0 .9rem 0;
    }
    .setup-note, .info-card, .feedback-card {
        background: #fff;
        border: 1px solid #DDEAF5;
        border-radius: 16px;
        padding: 1.1rem 1.3rem;
        box-shadow: 0 5px 18px rgba(18, 59, 99, .06);
        margin-bottom: .8rem;
    }
    .setup-note {
        border-left: 5px solid #FF7F50;
        color: #52667A;
        line-height: 1.65;
    }
    .question-card {
        background: #fff;
        border: 1px solid #FFD8C8;
        border-left: 6px solid #FF7F50;
        border-radius: 18px;
        padding: 1.4rem 1.55rem;
        margin: .8rem 0 1.3rem 0;
        box-shadow: 0 7px 22px rgba(255, 127, 80, .10);
    }
    .question-label {
        color: #E7653D;
        font-size: .78rem;
        font-weight: 800;
        text-transform: uppercase;
        letter-spacing: .6px;
        margin-bottom: .55rem;
    }
    .question-text {
        color: #243B53;
        font-size: 1.15rem;
        font-weight: 650;
        line-height: 1.7;
    }
    .score-card {
        background: #fff;
        border: 1px solid #DDEAF5;
        border-radius: 16px;
        padding: 1.15rem .8rem;
        text-align: center;
        min-height: 110px;
        box-shadow: 0 5px 16px rgba(18, 59, 99, .06);
    }
    .score-label {
        color: #718096;
        font-size: .75rem;
        font-weight: 800;
        text-transform: uppercase;
        letter-spacing: .5px;
    }
    .score-value {
        color: #FF7F50;
        font-size: 1.55rem;
        font-weight: 800;
        margin-top: .35rem;
        overflow-wrap: anywhere;
    }
    div.stButton > button {
        min-height: 44px;
        border-radius: 11px;
        font-weight: 750;
        border: 1px solid #FF7F50;
    }
    div.stButton > button[kind="primary"] {
        background: #FF7F50 !important;
        color: #fff !important;
        border-color: #FF7F50 !important;
    }
    div.stButton > button[kind="primary"]:hover {
        background: #F36F42 !important;
        border-color: #F36F42 !important;
        color: #fff !important;
    }
    div[data-testid="stProgress"] > div > div {
        background: #FF7F50 !important;
    }
    div[data-testid="stExpander"] {
        background: #fff;
        border: 1px solid #DDEAF5;
        border-radius: 14px;
    }
    @media (max-width: 768px) {
        .block-container {
            padding-left: 1rem;
            padding-right: 1rem;
        }
        .interview-title { font-size: 2rem; }
        .section-title { font-size: 1.2rem; }
    }
    </style>
    """,
    unsafe_allow_html=True,
)


# ============================================================
# SESSION STATE
# ============================================================

DEFAULTS = {
    "interview_engine": None,
    "interview_started": False,
    "interview_finished": False,
    "last_analysis": None,
    "final_report": None,
    "report_path": None,
    "start_error": None,
    "submit_error": None,
}

for key, value in DEFAULTS.items():
    if key not in st.session_state:
        st.session_state[key] = value


def reset_interview():
    """Reset only the interview page's state."""
    st.session_state.interview_engine = None
    st.session_state.interview_started = False
    st.session_state.interview_finished = False
    st.session_state.last_analysis = None
    st.session_state.final_report = None
    st.session_state.report_path = None
    st.session_state.start_error = None
    st.session_state.submit_error = None
    st.session_state.pop("candidate_answer_1", None)


def safe_score(value):
    try:
        return max(0.0, min(100.0, float(value)))
    except (TypeError, ValueError):
        return 0.0


def display_analysis(analysis):
    """Show the feedback returned by the existing answer analyzer."""
    if not isinstance(analysis, dict):
        if analysis:
            st.info(str(analysis))
        return

    score = safe_score(analysis.get("overall", 0))
    st.markdown("#### Feedback on your previous answer")

    metric_col, summary_col = st.columns([1, 3])
    with metric_col:
        st.metric("Answer score", f"{score:.1f}/100")
    with summary_col:
        summary = analysis.get("summary")
        if summary:
            st.write(str(summary))

    st.progress(int(score))

    strengths = analysis.get("strengths", [])
    improvements = analysis.get("improvements", [])

    left, right = st.columns(2)
    with left:
        st.markdown("**What went well**")
        if isinstance(strengths, list) and strengths:
            for item in strengths:
                st.success(str(item))
        else:
            st.write("No separate strengths were returned.")

    with right:
        st.markdown("**What to improve**")
        if isinstance(improvements, list) and improvements:
            for item in improvements:
                st.warning(str(item))
        else:
            st.write("No separate improvement points were returned.")


def finish_interview(engine):
    """Build and save the report using the existing engine methods."""
    report = engine.generate_final_report()
    st.session_state.final_report = report
    st.session_state.interview_finished = True
    st.session_state.interview_started = False

    try:
        st.session_state.report_path = engine.save_final_report()
    except Exception as error:
        # The in-memory report remains available for download.
        st.session_state.report_path = None
        st.warning(f"The report is ready, but the local JSON copy could not be saved: {error}")


# ============================================================
# PAGE HEADER
# ============================================================

st.markdown(
    '<div class="interview-title">🎤 AI Interview Simulator</div>',
    unsafe_allow_html=True,
)
st.markdown(
    """
    <div class="interview-subtitle">
        Practice realistic interviews with AI-generated questions,
        answer evaluation, adaptive difficulty and personalised feedback.
    </div>
    """,
    unsafe_allow_html=True,
)
st.divider()


# ============================================================
# COMPLETED INTERVIEW REPORT
# ============================================================

if st.session_state.interview_finished:
    report = st.session_state.final_report or {}
    overall = report.get("overall_performance", {})
    final_assessment = report.get("final_assessment", {})
    interview_info = report.get("interview", {})

    st.success("Your AI interview has been completed!")

    st.markdown('<div class="section-title">Interview Summary</div>', unsafe_allow_html=True)

    average_score = safe_score(overall.get("average_score", 0))
    questions_answered = interview_info.get("questions_answered", 0)
    strongest = str(overall.get("strongest_area") or "Not available").replace("_", " ").title()
    weakest = str(overall.get("weakest_area") or "Not available").replace("_", " ").title()

    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.markdown(
            f'<div class="score-card"><div class="score-label">Overall Score</div>'
            f'<div class="score-value">{average_score:.1f}/100</div></div>',
            unsafe_allow_html=True,
        )
    with c2:
        st.markdown(
            f'<div class="score-card"><div class="score-label">Questions</div>'
            f'<div class="score-value">{questions_answered}</div></div>',
            unsafe_allow_html=True,
        )
    with c3:
        st.markdown(
            f'<div class="score-card"><div class="score-label">Strongest Area</div>'
            f'<div class="score-value" style="font-size:1.05rem">{strongest}</div></div>',
            unsafe_allow_html=True,
        )
    with c4:
        st.markdown(
            f'<div class="score-card"><div class="score-label">Area to Improve</div>'
            f'<div class="score-value" style="font-size:1.05rem">{weakest}</div></div>',
            unsafe_allow_html=True,
        )

    st.divider()
    st.markdown('<div class="section-title">AI Interview Feedback</div>', unsafe_allow_html=True)
    recommendation = final_assessment.get("recommendation")
    if recommendation:
        st.info(str(recommendation))

    category_scores = overall.get("category_scores", {})
    if isinstance(category_scores, dict) and category_scores:
        st.markdown("#### Performance Breakdown")
        for category, value in category_scores.items():
            label = str(category).replace("_", " ").title()
            score = safe_score(value)
            st.write(f"**{label} — {score:.1f}/100**")
            st.progress(int(score))

    strengths = final_assessment.get("strengths", [])
    if strengths:
        st.markdown("#### Your Strengths")
        for item in strengths:
            st.success(str(item))

    improvements = final_assessment.get("areas_for_improvement", [])
    if improvements:
        st.markdown("#### Areas for Improvement")
        for item in improvements:
            st.warning(str(item))

    history = report.get("question_history", [])
    if history:
        st.divider()
        st.markdown('<div class="section-title">Interview Review</div>', unsafe_allow_html=True)
        for item in history:
            number = item.get("question_number", "?")
            with st.expander(f"Question {number}"):
                st.markdown(f"**Question**\n\n{item.get('question', '')}")
                st.markdown(f"**Your answer**\n\n{item.get('answer', '')}")
                analysis = item.get("analysis", {})
                if isinstance(analysis, dict):
                    score = safe_score(analysis.get("overall", 0))
                    st.write(f"**Score: {score:.1f}/100**")
                    st.progress(int(score))
                    if analysis.get("summary"):
                        st.info(str(analysis["summary"]))
                    if analysis.get("strengths"):
                        st.markdown("**Strengths**")
                        for point in analysis["strengths"]:
                            st.write(f"- {point}")
                    if analysis.get("improvements"):
                        st.markdown("**Improvements**")
                        for point in analysis["improvements"]:
                            st.write(f"- {point}")

    st.download_button(
        "Download Interview Report (JSON)",
        data=json.dumps(report, indent=2, ensure_ascii=False),
        file_name="skillbridge_interview_report.json",
        mime="application/json",
        use_container_width=True,
    )

    if st.session_state.report_path:
        st.caption(f"Report saved on the app server: {st.session_state.report_path}")

    st.divider()
    if st.button("Start New Interview", type="primary", use_container_width=True):
        reset_interview()
        st.rerun()

    render_footer()
    st.stop()


# ============================================================
# INTERVIEW SETUP
# ============================================================

if not st.session_state.interview_started:
    st.markdown('<div class="section-title">Interview Setup</div>', unsafe_allow_html=True)
    st.markdown(
        """
        <div class="setup-note">
            Personalise your interview by selecting your target role, experience,
            interview type, difficulty and skills. SkillBridge AI will generate
            questions for your selected profile and evaluate each submitted answer.
        </div>
        """,
        unsafe_allow_html=True,
    )

    left_col, right_col = st.columns(2, gap="large")

    with left_col:
        st.subheader("Candidate Details")
        candidate_name = st.text_input("Candidate Name", placeholder="Enter your name", key="setup_candidate_name")
        target_role = st.selectbox(
            "Target Role",
            [
                "AI / Machine Learning Engineer",
                "Data Scientist",
                "Data Analyst",
                "Software Developer",
                "Python Developer",
                "General Software Engineering",
            ],
            key="setup_target_role",
        )
        experience = st.selectbox(
            "Experience Level",
            ["Beginner", "Intermediate", "Advanced"],
            key="setup_experience",
        )
        skills = st.text_input(
            "Skills",
            placeholder="Example: Python, SQL, Machine Learning",
            key="setup_skills",
        )

    with right_col:
        st.subheader("Interview Preferences")
        interview_type = st.selectbox(
            "Interview Type",
            ["Technical", "Behavioral", "Logical Reasoning", "Problem Solving", "Mixed"],
            key="setup_interview_type",
        )
        difficulty = st.selectbox(
            "Starting Difficulty",
            ["Beginner", "Intermediate", "Advanced"],
            index=1,
            key="setup_difficulty",
        )
        total_questions = st.slider(
            "Number of Questions",
            min_value=3,
            max_value=15,
            value=5,
            key="setup_total_questions",
        )

    st.divider()

    if st.button("Start AI Interview", type="primary", use_container_width=True):
        if not candidate_name.strip():
            st.error("Please enter your name before starting.")
        elif not skills.strip():
            st.error("Please enter at least one skill before starting.")
        else:
            try:
                engine = InterviewEngine(
                    candidate_name=candidate_name.strip(),
                    target_role=target_role,
                    experience=experience,
                    skills=skills.strip(),
                    interview_type=interview_type,
                    difficulty=difficulty,
                    total_questions=total_questions,
                    resume_profile={},
                )

                # This is the Gemini question-generation call. It is synchronous,
                # so show a spinner while the existing engine creates question 1.
                with st.spinner("Gemini is preparing your first interview question..."):
                    first_question = engine.start_interview()

                if not first_question or not str(first_question).strip():
                    raise RuntimeError("The AI returned an empty first question.")

                st.session_state.interview_engine = engine
                st.session_state.interview_started = True
                st.session_state.interview_finished = False
                st.session_state.last_analysis = None
                st.session_state.final_report = None
                st.session_state.report_path = None
                st.session_state.submit_error = None
                st.rerun()

            except Exception as error:
                st.error("Unable to start the AI interview.")
                st.exception(error)


# ============================================================
# ACTIVE INTERVIEW
# ============================================================

else:
    engine = st.session_state.interview_engine

    if engine is None:
        st.session_state.interview_started = False
        st.error("The interview session was not found. Please start a new interview.")
        st.rerun()

    current_question = engine.current_question

    if not current_question:
        try:
            finish_interview(engine)
            st.rerun()
        except Exception as error:
            st.error("The interview ended, but the final report could not be generated.")
            st.exception(error)
            st.stop()

    question_number = int(engine.question_number)
    total_questions = int(engine.total_questions)
    progress = min(question_number / max(total_questions, 1), 1.0)

    st.markdown('<div class="section-title">Your Interview</div>', unsafe_allow_html=True)

    a, b, c = st.columns(3)
    with a:
        st.metric("Candidate", engine.candidate_name)
    with b:
        st.metric("Target Role", engine.target_role)
    with c:
        st.metric("Difficulty", engine.difficulty)

    st.progress(progress, text=f"Question {question_number} of {total_questions}")

    st.markdown(
        f"""
        <div class="question-card">
            <div class="question-label">AI Interview Question {question_number}</div>
            <div class="question-text">{str(current_question)}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    if st.session_state.last_analysis:
        display_analysis(st.session_state.last_analysis)
        st.divider()

    st.markdown("#### Your Answer")
    answer_key = f"candidate_answer_{question_number}"

    with st.form(key=f"answer_form_{question_number}", clear_on_submit=False):
        answer = st.text_area(
            "Type your answer below",
            key=answer_key,
            height=180,
            placeholder="Write your answer clearly. Include your reasoning and examples where relevant.",
            label_visibility="collapsed",
        )
        submitted = st.form_submit_button(
            "Submit Answer",
            type="primary",
            use_container_width=True,
        )

    if submitted:
        if not answer or not answer.strip():
            st.warning("Please enter an answer before submitting.")
        else:
            try:
                with st.spinner("Evaluating your answer and preparing the next question..."):
                    next_question = engine.submit_answer(
                        answer.strip(),
                        answer_source="typed",
                    )

                st.session_state.last_analysis = engine.get_current_analysis()

                if next_question is None or engine.is_finished():
                    finish_interview(engine)

                st.rerun()

            except Exception as error:
                st.session_state.submit_error = str(error)
                st.error("Your answer could not be processed. Your current question is still shown.")
                st.exception(error)

    if st.session_state.submit_error:
        st.warning(st.session_state.submit_error)

    st.divider()
    if st.button("End Interview and View Current Report", use_container_width=True):
        if engine.history:
            try:
                # This ends early only when the user explicitly requests it.
                engine.current_question = None
                finish_interview(engine)
                st.rerun()
            except Exception as error:
                st.error("Could not create the report.")
                st.exception(error)
        else:
            st.warning("Answer at least one question before ending the interview.")

render_footer()
