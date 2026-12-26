# import streamlit as st

# from modules.interview_engine import InterviewEngine
# from modules.speech import record_and_transcribe
# from modules.voice_output import speak_text


# # ============================================================
# # PAGE CONFIGURATION
# # ============================================================

# st.set_page_config(
#     page_title="Advanced AI Interview Simulator",
#     page_icon="🤖",
#     layout="wide"
# )


# # ============================================================
# # SESSION STATE INITIALIZATION
# # ============================================================

# if "engine" not in st.session_state:
#     st.session_state.engine = None

# if "current_question" not in st.session_state:
#     st.session_state.current_question = None

# if "interview_started" not in st.session_state:
#     st.session_state.interview_started = False

# if "last_analysis" not in st.session_state:
#     st.session_state.last_analysis = None

# if "voice_answer" not in st.session_state:
#     st.session_state.voice_answer = ""

# if "voice_mode" not in st.session_state:
#     st.session_state.voice_mode = True


# # ============================================================
# # HEADER
# # ============================================================

# st.title("🤖 Advanced AI Interview Simulator")

# st.write(
#     "Practice with an adaptive AI interviewer that generates "
#     "questions dynamically based on your role, skills, "
#     "experience, and previous answers."
# )


# # ============================================================
# # INTERVIEW SETUP SCREEN
# # ============================================================

# if not st.session_state.interview_started:

#     st.header("🎯 Interview Setup")

#     col1, col2 = st.columns(2)

#     # --------------------------------------------------------
#     # LEFT COLUMN
#     # --------------------------------------------------------

#     with col1:

#         candidate_name = st.text_input(
#             "Candidate Name",
#             placeholder="Enter your name"
#         )

#         target_role = st.text_input(
#             "Target Role",
#             placeholder="e.g. Python Developer"
#         )

#         experience = st.selectbox(
#             "Experience Level",
#             [
#                 "Beginner",
#                 "Intermediate",
#                 "Advanced"
#             ]
#         )

#     # --------------------------------------------------------
#     # RIGHT COLUMN
#     # --------------------------------------------------------

#     with col2:

#         skills = st.text_area(
#             "Skills",
#             placeholder=(
#                 "e.g. Python, SQL, Machine Learning, "
#                 "Flask, Data Structures"
#             )
#         )

#         interview_type = st.selectbox(
#             "Interview Type",
#             [
#                 "Technical",
#                 "Behavioral",
#                 "Logical Reasoning",
#                 "Problem Solving",
#                 "Mixed"
#             ]
#         )

#         difficulty = st.selectbox(
#             "Starting Difficulty",
#             [
#                 "Beginner",
#                 "Intermediate",
#                 "Advanced"
#             ]
#         )

#     # --------------------------------------------------------
#     # INTERVIEW OPTIONS
#     # --------------------------------------------------------

#     total_questions = st.slider(
#         "Number of Questions",
#         min_value=3,
#         max_value=15,
#         value=8
#     )

#     voice_mode = st.checkbox(
#         "🎤 Enable Voice Interview",
#         value=True
#     )

#     st.divider()

#     # --------------------------------------------------------
#     # START INTERVIEW
#     # --------------------------------------------------------

#     if st.button(
#         "🚀 Start Interview",
#         type="primary",
#         use_container_width=True
#     ):

#         # Validate input

#         if not candidate_name.strip():

#             st.error(
#                 "Please enter your name."
#             )

#         elif not target_role.strip():

#             st.error(
#                 "Please enter the target role."
#             )

#         elif not skills.strip():

#             st.error(
#                 "Please enter at least one skill."
#             )

#         else:

#             with st.spinner(
#                 "AI interviewer is preparing your first question..."
#             ):

#                 # Create interview engine

#                 engine = InterviewEngine(
#                     candidate_name=candidate_name,
#                     target_role=target_role,
#                     experience=experience,
#                     skills=skills,
#                     interview_type=interview_type,
#                     difficulty=difficulty,
#                     total_questions=total_questions
#                 )

#                 # Generate first question

#                 question = engine.start_interview()

#                 # Start continuous webcam visual analysis
#                 try:

#                     engine.start_visual_analysis()

#                 except Exception as error:

#                     st.warning(
#                         f"Visual analysis unavailable: {error}"
#                     )
#                 # Save session information
#                 st.session_state.engine = engine
#                 st.session_state.current_question = question

#                 st.session_state.voice_mode = voice_mode
#                 st.session_state.voice_answer = ""

#                 st.session_state.last_analysis = None

#                 st.session_state.interview_started = True

#                 # AI speaks the first question

#                 if voice_mode:

#                     try:

#                         speak_text(question)

#                     except Exception as error:

#                         st.warning(
#                             f"Voice output unavailable: {error}"
#                         )

#                 st.rerun()


# # ============================================================
# # INTERVIEW SCREEN
# # ============================================================

# else:

#     engine = st.session_state.engine

#     # --------------------------------------------------------
#     # SAFETY CHECK
#     # --------------------------------------------------------

#     if engine is None:

#         st.error(
#             "Interview session could not be loaded."
#         )

#         st.stop()

#     # --------------------------------------------------------
#     # INTERVIEW STATUS
#     # --------------------------------------------------------

#     col1, col2, col3 = st.columns(3)

#     with col1:

#         st.metric(
#             "Question",
#             f"{engine.question_number} / "
#             f"{engine.total_questions}"
#         )

#     with col2:

#         st.metric(
#             "Difficulty",
#             engine.difficulty
#         )

#     with col3:

#         progress = (
#             engine.question_number /
#             engine.total_questions
#         )

#         st.metric(
#             "Progress",
#             f"{int(progress * 100)}%"
#         )

#     st.progress(
#         min(progress, 1.0)
#     )

#     st.divider()

#     # --------------------------------------------------------
#     # AI INTERVIEWER
#     # --------------------------------------------------------

#     st.subheader("🤖 AI Interviewer")

#     st.info(
#         st.session_state.current_question
#     )

#     # --------------------------------------------------------
#     # REPLAY QUESTION
#     # --------------------------------------------------------

#     if st.session_state.voice_mode:

#         if st.button(
#             "🔊 Replay Question"
#         ):

#             try:

#                 speak_text(
#                     st.session_state.current_question
#                 )

#             except Exception as error:

#                 st.error(
#                     f"Unable to play question: {error}"
#                 )

#     st.divider()

#     # ========================================================
#     # ANSWER SECTION
#     # ========================================================

#     st.subheader("🎤 Your Answer")

#     st.write(
#         "Type your answer or use the microphone."
#     )

#     col1, col2 = st.columns(2)

#     # --------------------------------------------------------
#     # TEXT ANSWER
#     # --------------------------------------------------------

#     with col1:

#         st.write("### 📝 Text Answer")

#         answer = st.text_area(
#             "Type your answer",
#             height=200,
#             placeholder=(
#                 "Enter your interview answer here...")
#             # ),
#             # key="text_answer"
#         )

#     # --------------------------------------------------------
#     # VOICE ANSWER
#     # --------------------------------------------------------

#     with col2:

#         st.write("### 🎙️ Voice Answer")

#         if st.button(
#             "🎤 Start Recording",
#             use_container_width=True
#         ):

#             with st.spinner(
#                 "Listening... Please speak your answer."
#             ):

#                 try:

#                     voice_answer = (
#                         record_and_transcribe()
#                     )

#                     if voice_answer:

#                         st.session_state.voice_answer = (
#                             voice_answer
#                         )

#                         st.success(
#                             "Speech successfully converted to text."
#                         )

#                     else:

#                         st.warning(
#                             "I couldn't understand the audio. "
#                             "Please try again."
#                         )

#                 except Exception as error:

#                     st.error(
#                         f"Microphone error: {error}"
#                     )

#         # Display transcription

#         if st.session_state.voice_answer:

#             st.write(
#                 "### Transcribed Answer"
#             )

#             st.text_area(
#                 "Speech-to-text result",
#                 value=st.session_state.voice_answer,
#                 height=150,
#                 disabled=True
#             )

#             if st.button(
#                 "🗑️ Clear Voice Answer"
#             ):

#                 st.session_state.voice_answer = ""

#                 st.rerun()

#     st.divider()

#     # ========================================================
#     # SUBMIT ANSWER
#     # ========================================================

#     if st.button(
#         "✅ Submit Answer",
#         type="primary",
#         use_container_width=True
#     ):

#         # ----------------------------------------------------
#         # Determine which answer to use
#         # ----------------------------------------------------

#         typed_answer = answer.strip()

#         voice_answer = (
#             st.session_state.voice_answer.strip()
#         )

#         # Prefer typed answer if provided.
#         # Otherwise use voice transcription.

#         if typed_answer:

#             final_answer = typed_answer

#         else:

#             final_answer = voice_answer

#         # ----------------------------------------------------
#         # Validate answer
#         # ----------------------------------------------------

#         if not final_answer:

#             st.warning(
#                 "Please type an answer or record a voice answer "
#                 "before submitting."
#             )

#         else:

#             # ------------------------------------------------
#             # Submit to interview engine
#             # ------------------------------------------------

#             with st.spinner(
#                 "🧠 AI is analyzing your answer..."
#             ):

#                 try:

#                     next_question = (
#                         engine.submit_answer(
#                             final_answer
#                         )
#                     )

#                     # Save latest analysis

#                     st.session_state.last_analysis = (
#                         engine.get_current_analysis()
#                     )

#                     # Clear old answers

#                     st.session_state.voice_answer = ""

#                     # Clear text input

#                     #st.session_state.text_answer = ""

#                     # ------------------------------------------------
#                     # Continue interview
#                     # ------------------------------------------------

#                     if next_question:

#                         st.session_state.current_question = (
#                             next_question
#                         )

#                         # AI speaks next question

#                         if st.session_state.voice_mode:

#                             try:

#                                 speak_text(
#                                     next_question
#                                 )

#                             except Exception as error:

#                                 st.warning(
#                                     f"Voice output unavailable: "
#                                     f"{error}"
#                                 )

#                         st.rerun()

#                     # ------------------------------------------------
#                     # Interview finished
#                     # ------------------------------------------------

#                     else:

#                         st.session_state.current_question = None

#                         st.rerun()

#                 except Exception as error:

#                     st.error(
#                         f"An error occurred while processing "
#                         f"your answer: {error}"
#                     )


#     # ========================================================
#     # LATEST ANSWER ANALYSIS
#     # ========================================================

#     if st.session_state.last_analysis:

#         st.divider()

#         st.subheader(
#             "📊 Latest Answer Evaluation"
#         )

#         analysis = (
#             st.session_state.last_analysis
#         )

#         # ----------------------------------------------------
#         # Scores
#         # ----------------------------------------------------

#         col1, col2, col3 = st.columns(3)

#         with col1:

#             st.metric(
#                 "Technical",
#                 analysis.get(
#                     "technical_correctness",
#                     0
#                 )
#             )

#             st.metric(
#                 "Depth",
#                 analysis.get(
#                     "depth",
#                     0
#                 )
#             )

#         with col2:

#             st.metric(
#                 "Relevance",
#                 analysis.get(
#                     "relevance",
#                     0
#                 )
#             )

#             st.metric(
#                 "Logical Reasoning",
#                 analysis.get(
#                     "logical_reasoning",
#                     0
#                 )
#             )

#         with col3:

#             st.metric(
#                 "Communication",
#                 analysis.get(
#                     "communication",
#                     0
#                 )
#             )

#             st.metric(
#                 "Overall",
#                 analysis.get(
#                     "overall",
#                     0
#                 )
#             )

#         # ----------------------------------------------------
#         # Summary
#         # ----------------------------------------------------

#         st.write(
#             "**Summary:**"
#         )

#         st.write(
#             analysis.get(
#                 "summary",
#                 "No summary available."
#             )
#         )

#         # ----------------------------------------------------
#         # Strengths
#         # ----------------------------------------------------

#         strengths = analysis.get(
#             "strengths",
#             []
#         )

#         if strengths:

#             st.write(
#                 "**Strengths:**"
#             )

#             for strength in strengths:

#                 st.write(
#                     f"• {strength}"
#                 )

#         # ----------------------------------------------------
#         # Improvements
#         # ----------------------------------------------------

#         improvements = analysis.get(
#             "improvements",
#             []
#         )

#         if improvements:

#             st.write(
#                 "**Areas for Improvement:**"
#             )

#             for improvement in improvements:

#                 st.write(
#                     f"• {improvement}"
#                 )


# # ============================================================
# # INTERVIEW COMPLETE
# # ============================================================

# if (
#     st.session_state.interview_started
#     and st.session_state.engine is not None
#     and st.session_state.engine.is_finished()
# ):

#     engine = st.session_state.engine

#     st.divider()

#     st.success(
#         "🎉 Interview completed successfully!"
#     )

#     st.header(
#         "📋 Interview Summary"
#     )

#     history = engine.get_history()

#     if history:

#         # ----------------------------------------------------
#         # Calculate average score
#         # ----------------------------------------------------

#         total_score = sum(
#             item["analysis"].get(
#                 "overall",
#                 0
#             )
#             for item in history
#         )

#         average_score = (
#             total_score / len(history)
#         )

#         st.metric(
#             "Average Answer Score",
#             f"{average_score:.1f} / 100"
#         )

#         st.write(
#             f"You completed **{len(history)}** "
#             f"interview questions."
#         )

#         # ----------------------------------------------------
#         # Question-by-question results
#         # ----------------------------------------------------

#         st.subheader(
#             "Question Results"
#         )

#         for item in history:

#             with st.expander(
#                 f"Question {item['question_number']} "
#                 f"— Score: "
#                 f"{item['analysis'].get('overall', 0)}/100"
#             ):

#                 st.write(
#                     "**Question:**"
#                 )

#                 st.write(
#                     item["question"]
#                 )

#                 st.write(
#                     "**Candidate Answer:**"
#                 )

#                 st.write(
#                     item["answer"]
#                 )

#                 st.write(
#                     "**AI Evaluation:**"
#                 )

#                 st.write(
#                     item["analysis"].get(
#                         "summary",
#                         ""
#                     )
#                 )

#     else:

#         st.info(
#             "No interview responses were recorded."
#         )

#     st.divider()

#     # --------------------------------------------------------
#     # Start new interview
#     # --------------------------------------------------------

#     if st.button(
#         "🔄 Start New Interview",
#         use_container_width=True
#     ):

#         # Reset all session variables

#         st.session_state.engine = None

#         st.session_state.current_question = None

#         st.session_state.interview_started = False

#         st.session_state.last_analysis = None

#         st.session_state.voice_answer = ""

#         st.session_state.voice_mode = True

#         st.rerun()


import os
import tempfile

import av
import streamlit as st

from streamlit_webrtc import (
    webrtc_streamer,
    WebRtcMode,
    RTCConfiguration,
)

from modules.interview_engine import InterviewEngine
from modules.speech import record_and_transcribe
from modules.voice_output import speak_text
from modules.visual_analyzer import VisualAnalyzer
from modules.resume_parser import ResumeParser
from modules.report_generator import ReportGenerator


# =========================================================
# PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="Advanced AI Interview Simulator",
    page_icon="🤖",
    layout="wide",
)


# =========================================================
# SESSION STATE
# =========================================================

defaults = {
    "engine": None,
    "current_question": None,
    "interview_started": False,
    "last_analysis": None,
    "voice_answer": "",
    "voice_mode": True,
    "visual_analyzer": None,
    "visual_mode": False,
    "resume_profile": {},
    "resume_filename": None,
    "final_report_path": None,
    "final_html_path": None,
    "visual_camera_started": False,
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# =========================================================
# RESUME PARSER
# =========================================================

def parse_uploaded_resume(uploaded_file):
    """
    Uses the project's ResumeParser.

    The uploaded Streamlit file is temporarily written
    to disk because ResumeParser expects a file path.
    """

    if uploaded_file is None:
        return {}

    suffix = os.path.splitext(
        uploaded_file.name
    )[1].lower()

    if suffix not in {
        ".pdf",
        ".docx",
        ".txt",
    }:
        st.error(
            "Unsupported resume format. "
            "Please upload PDF, DOCX, or TXT."
        )
        return {}

    temp_path = None

    try:
        with tempfile.NamedTemporaryFile(
            delete=False,
            suffix=suffix,
        ) as temp_file:

            temp_file.write(
                uploaded_file.getvalue()
            )

            temp_path = temp_file.name

        parser = ResumeParser(temp_path)

        profile = parser.parse()

        if not profile:
            return {}

        profile["file_name"] = uploaded_file.name

        return profile

    except Exception as error:
        st.error(
            f"Could not parse resume: {error}"
        )
        return {}

    finally:
        if temp_path:
            try:
                os.remove(temp_path)
            except Exception:
                pass


# =========================================================
# WEBRTC CONFIGURATION
# =========================================================

RTC_CONFIGURATION = RTCConfiguration(
    {
        "iceServers": [
            {
                "urls": [
                    "stun:stun.l.google.com:19302"
                ]
            }
        ]
    }
)


# =========================================================
# WEBRTC VIDEO CALLBACK
# =========================================================

def video_frame_callback(video_frame):
    """
    Process webcam frames through VisualAnalyzer.

    IMPORTANT:
    Do not use Streamlit UI/session-state operations
    inside this callback because it runs in a media thread.
    """

    analyzer = st.session_state.get(
        "visual_analyzer"
    )

    if analyzer is None:
        return video_frame

    try:
        frame = video_frame.to_ndarray(
            format="bgr24"
        )

        result = analyzer.process_frame(
            frame
        )

        if not result:
            return video_frame

        output_frame = result.get(
            "frame",
            frame,
        )

        return av.VideoFrame.from_ndarray(
            output_frame,
            format="bgr24",
        )

    except Exception as error:
        print(
            f"Visual frame error: {error}"
        )

        return video_frame


# =========================================================
# HEADER
# =========================================================

st.title(
    "🤖 Advanced AI Interview Simulator"
)

st.caption(
    "Adaptive AI interviewing • Resume-aware questions • "
    "Speech-to-text • Optional visual analysis • Final report"
)


# =========================================================
# SETUP SCREEN
# =========================================================

if not st.session_state.interview_started:

    st.header(
        "Interview Setup"
    )

    # =====================================================
    # RESUME
    # =====================================================

    st.subheader(
        "📄 Candidate Resume"
    )

    st.write(
        "Upload your resume to allow the AI interviewer "
        "to create questions based on your actual projects, "
        "skills, and experience."
    )

    uploaded_resume = st.file_uploader(
        "Upload Resume",
        type=[
            "pdf",
            "docx",
            "txt",
        ],
        help=(
            "Supported formats: PDF, DOCX and TXT."
        ),
    )

    if uploaded_resume:

        if (
            st.session_state.resume_filename
            != uploaded_resume.name
        ):

            with st.spinner(
                "Reading and analyzing resume..."
            ):

                resume_profile = (
                    parse_uploaded_resume(
                        uploaded_resume
                    )
                )

            st.session_state.resume_profile = (
                resume_profile
            )

            st.session_state.resume_filename = (
                uploaded_resume.name
            )

        resume_profile = (
            st.session_state.resume_profile
        )

        if resume_profile:

            st.success(
                f"Resume loaded successfully: "
                f"{uploaded_resume.name}"
            )

            # -------------------------------------------------
            # Resume summary cards
            # -------------------------------------------------

            col1, col2, col3 = st.columns(3)

            with col1:

                projects = resume_profile.get(
                    "projects",
                    "",
                )

                if isinstance(projects, str):
                    project_count = len(
                        [
                            line
                            for line in projects.splitlines()
                            if line.strip()
                        ]
                    )
                elif isinstance(projects, list):
                    project_count = len(projects)
                else:
                    project_count = 0

                st.metric(
                    "Projects",
                    project_count,
                )

            with col2:

                skills_data = resume_profile.get(
                    "skills",
                    [],
                )

                if isinstance(skills_data, list):
                    skill_count = len(skills_data)
                elif isinstance(skills_data, str):
                    skill_count = len(
                        [
                            skill
                            for skill in skills_data.split(",")
                            if skill.strip()
                        ]
                    )
                else:
                    skill_count = 0

                st.metric(
                    "Skills",
                    skill_count,
                )

            with col3:

                experience_text = (
                    resume_profile.get(
                        "experience",
                        "",
                    )
                )

                st.metric(
                    "Experience Data",
                    "Available"
                    if experience_text
                    else "Not found",
                )

            with st.expander(
                "📋 Preview Extracted Resume"
            ):

                st.write(
                    "**Candidate Name**"
                )

                st.write(
                    resume_profile.get(
                        "candidate_name",
                        "",
                    )
                    or "Not detected"
                )

                st.write(
                    "**Skills**"
                )

                skills_list = resume_profile.get(
                    "skills",
                    [],
                )

                if isinstance(skills_list, list):
                    if skills_list:
                        st.write(
                            ", ".join(
                                str(skill)
                                for skill in skills_list
                            )
                        )
                    else:
                        st.write(
                            "No skills detected."
                        )
                elif skills_list:
                    st.write(
                        str(skills_list)
                    )
                else:
                    st.write(
                        "No skills detected."
                    )

                st.write(
                    "**Resume Text**"
                )

                st.text(
                    resume_profile.get(
                        "raw_text",
                        "",
                    )[:7000]
                )

    st.divider()

    # =====================================================
    # BASIC INFORMATION
    # =====================================================

    st.subheader(
        "👤 Candidate Information"
    )

    resume_name = (
        st.session_state.resume_profile.get(
            "candidate_name",
            "",
        )
    )

    resume_skills = (
        st.session_state.resume_profile.get(
            "skills",
            [],
        )
    )

    default_skills = ""

    if resume_skills:

        if isinstance(resume_skills, list):

            default_skills = ", ".join(
                str(skill)
                for skill in resume_skills
            )

        else:

            default_skills = str(
                resume_skills
            )

    col1, col2 = st.columns(2)

    with col1:

        candidate_name = st.text_input(
            "Candidate Name",
            value=resume_name,
            placeholder="Enter your name",
        )

        target_role = st.text_input(
            "Target Role",
            placeholder="e.g. Python Developer",
        )

        experience = st.selectbox(
            "Experience Level",
            [
                "Beginner",
                "Intermediate",
                "Advanced",
            ],
        )

    with col2:

        skills = st.text_area(
            "Skills",
            value=default_skills,
            placeholder=(
                "e.g. Python, SQL, Machine Learning, "
                "Flask, Data Structures"
            ),
            help=(
                "Skills extracted from the resume are "
                "automatically filled here. You can edit them."
            ),
        )

        interview_type = st.selectbox(
            "Interview Type",
            [
                "Technical",
                "Behavioral",
                "Logical Reasoning",
                "Problem Solving",
                "Mixed",
            ],
        )

        difficulty = st.selectbox(
            "Starting Difficulty",
            [
                "Beginner",
                "Intermediate",
                "Advanced",
            ],
        )

    # =====================================================
    # OPTIONS
    # =====================================================

    st.subheader(
        "⚙️ Interview Options"
    )

    total_questions = st.slider(
        "Number of Questions",
        min_value=3,
        max_value=15,
        value=8,
    )

    col1, col2 = st.columns(2)

    with col1:

        voice_mode = st.checkbox(
            "🎤 Enable Voice Interview",
            value=True,
            help=(
                "The interviewer can speak questions "
                "and you can answer using speech-to-text."
            ),
        )

    with col2:

        visual_mode = st.checkbox(
            "📷 Enable Visual Analysis",
            value=True,
            help=(
                "If the webcam works, observable signals "
                "such as face visibility, framing and "
                "movement will be recorded."
            ),
        )

    st.caption(
        "Visual analysis is optional. If your camera does "
        "not work, the interview can still continue."
    )

    st.divider()

    # =====================================================
    # START
    # =====================================================

    if st.button(
        "🚀 Start Interview",
        type="primary",
        use_container_width=True,
    ):

        if not candidate_name.strip():

            st.error(
                "Please enter your name."
            )

        elif not target_role.strip():

            st.error(
                "Please enter the target role."
            )

        elif not skills.strip():

            st.error(
                "Please enter at least one skill."
            )

        else:

            with st.spinner(
                "AI interviewer is preparing "
                "your first question..."
            ):

                try:

                    engine = InterviewEngine(
                        candidate_name=(
                            candidate_name.strip()
                        ),
                        target_role=(
                            target_role.strip()
                        ),
                        experience=experience,
                        skills=skills.strip(),
                        interview_type=interview_type,
                        difficulty=difficulty,
                        total_questions=(
                            total_questions
                        ),
                        resume_profile=(
                            st.session_state.resume_profile
                        ),
                    )

                    question = (
                        engine.start_interview()
                    )

                    st.session_state.engine = (
                        engine
                    )

                    st.session_state.current_question = (
                        question
                    )

                    st.session_state.voice_mode = (
                        voice_mode
                    )

                    st.session_state.visual_mode = (
                        visual_mode
                    )

                    st.session_state.final_report_path = (
                        None
                    )

                    st.session_state.final_html_path = (
                        None
                    )

                    # -----------------------------------------
                    # Visual Analyzer
                    # -----------------------------------------

                    if visual_mode:

                        try:

                            analyzer = (
                                VisualAnalyzer()
                            )

                            st.session_state.visual_analyzer = (
                                analyzer
                            )

                            engine.set_visual_analyzer(
                                analyzer
                            )

                            engine.start_visual_analysis()

                        except Exception as error:

                            print(
                                "Visual analyzer "
                                f"initialization error: {error}"
                            )

                            st.session_state.visual_analyzer = (
                                None
                            )

                            st.warning(
                                "Camera analysis could not "
                                "be initialized. The interview "
                                "will continue without visual "
                                "analysis."
                            )

                    else:

                        st.session_state.visual_analyzer = (
                            None
                        )

                    st.session_state.interview_started = (
                        True
                    )

                except Exception as error:

                    st.error(
                        f"Could not start interview: {error}"
                    )

                    st.stop()

            if voice_mode:

                try:

                    speak_text(
                        question
                    )

                except Exception as error:

                    st.warning(
                        f"Voice output unavailable: {error}"
                    )

            st.rerun()


# =========================================================
# INTERVIEW SCREEN
# =========================================================

else:

    engine = (
        st.session_state.engine
    )

    if engine is None:

        st.session_state.interview_started = False

        st.rerun()

    # =====================================================
    # HEADER METRICS
    # =====================================================

    col1, col2, col3, col4 = st.columns(4)

    with col1:

        st.metric(
            "Question",
            f"{engine.question_number} / "
            f"{engine.total_questions}",
        )

    with col2:

        st.metric(
            "Difficulty",
            engine.difficulty,
        )

    with col3:

        progress = (
            engine.question_number
            / engine.total_questions
        )

        st.metric(
            "Progress",
            f"{int(progress * 100)}%",
        )

    with col4:

        if st.session_state.visual_analyzer:

            st.metric(
                "Visual Analysis",
                "Enabled",
            )

        else:

            st.metric(
                "Visual Analysis",
                "Unavailable",
            )

    st.progress(
        min(progress, 1.0)
    )

    st.divider()

    # =====================================================
    # QUESTION + CAMERA
    # =====================================================

    left, right = st.columns(
        [2.2, 1]
    )

    with left:

        st.subheader(
            "🤖 AI Interviewer"
        )

        st.info(
            st.session_state.current_question
        )

        st.caption(
            "Answer the question as you would "
            "during a real interview."
        )

    with right:

        st.subheader(
            "📷 Your Camera"
        )

        analyzer = (
            st.session_state.get(
                "visual_analyzer"
            )
        )

        if analyzer is not None:

            try:

                webrtc_ctx = webrtc_streamer(
                    key="interview-camera",
                    mode=WebRtcMode.SENDRECV,
                    rtc_configuration=(
                        RTC_CONFIGURATION
                    ),
                    media_stream_constraints={
                        "video": True,
                        "audio": False,
                    },
                    video_frame_callback=(
                        video_frame_callback
                    ),
                    async_processing=True,
                )

                if not webrtc_ctx.state.playing:

                    st.caption(
                        "Press START in the camera "
                        "panel to enable your webcam."
                    )

                else:

                    st.success(
                        "Camera active"
                    )

            except Exception as error:

                st.warning(
                    "Camera is unavailable. "
                    "The interview can continue."
                )

                print(
                    f"WebRTC error: {error}"
                )

        else:

            st.info(
                "Visual analysis is disabled."
            )

    st.divider()

    # =====================================================
    # ANSWER
    # =====================================================

    st.subheader(
        "🎤 Your Answer"
    )

    st.write(
        "Type your answer or use speech-to-text. "
        "When you use the microphone, the resulting "
        "transcript is stored as your official answer."
    )

    col1, col2 = st.columns(2)

    # =====================================================
    # TYPED ANSWER
    # =====================================================

    with col1:

        answer = st.text_area(
            "⌨️ Type your answer",
            height=200,
            placeholder=(
                "Enter your interview answer here..."
            ),
            key=(
                f"answer_"
                f"{engine.question_number}"
            ),
        )

    # =====================================================
    # VOICE ANSWER
    # =====================================================

    with col2:

        st.write(
            "### 🎙️ Speech-to-Text"
        )

        if st.button(
            "🎤 Record Answer",
            use_container_width=True,
        ):

            with st.spinner(
                "Listening... Please speak your complete answer."
            ):

                try:

                    voice_answer = (
                        record_and_transcribe()
                    )

                    if voice_answer:

                        st.session_state.voice_answer = (
                            voice_answer
                        )

                        st.success(
                            "Speech converted to text."
                        )

                    else:

                        st.warning(
                            "I couldn't understand the audio."
                        )

                except Exception as error:

                    st.error(
                        f"Microphone error: {error}"
                    )

        if st.session_state.voice_answer:

            st.write(
                "**Transcript:**"
            )

            st.info(
                st.session_state.voice_answer
            )

            st.caption(
                "This transcript will be saved as "
                "your answer when submitted."
            )

    # =====================================================
    # SUBMIT
    # =====================================================

    if st.button(
        "✅ Submit Answer",
        type="primary",
        use_container_width=True,
    ):

        typed_answer = (
            answer.strip()
            if answer
            else ""
        )

        transcript = (
            st.session_state.voice_answer.strip()
            if st.session_state.voice_answer
            else ""
        )

        # =================================================
        # DETERMINE FINAL ANSWER
        # =================================================

        if typed_answer:

            final_answer = typed_answer
            answer_source = "typed"

        elif transcript:

            final_answer = transcript
            answer_source = "speech_to_text"

        else:

            final_answer = ""
            answer_source = "typed"

        if not final_answer:

            st.warning(
                "Please enter or record an answer "
                "before submitting."
            )

        else:

            with st.spinner(
                "AI is analyzing your answer..."
            ):

                # -----------------------------------------
                # Capture latest visual metrics
                # -----------------------------------------

                visual_metrics = None

                analyzer = (
                    st.session_state.get(
                        "visual_analyzer"
                    )
                )

                if analyzer is not None:

                    try:

                        visual_metrics = (
                            analyzer.get_metrics()
                        )

                    except Exception as error:

                        print(
                            "Visual metrics error: "
                            f"{error}"
                        )

                        visual_metrics = None

                if visual_metrics:

                    engine.record_visual_metrics(
                        visual_metrics
                    )

                # -----------------------------------------
                # Submit answer
                # -----------------------------------------

                try:

                    next_question = (
                        engine.submit_answer(
                            final_answer,
                            answer_source=answer_source,
                        )
                    )

                    st.session_state.last_analysis = (
                        engine.get_current_analysis()
                    )

                    # -----------------------------------------
                    # Clear transcript
                    # -----------------------------------------

                    st.session_state.voice_answer = ""

                except Exception as error:

                    st.error(
                        f"Could not submit answer: {error}"
                    )

                    st.stop()

                # =========================================
                # INTERVIEW FINISHED
                # =========================================

                if next_question is None:

                    st.session_state.current_question = (
                        None
                    )

                    # Stop camera safely.
                    try:

                        engine.stop_visual_analysis()

                    except Exception:

                        pass

                    st.rerun()

                # =========================================
                # NEXT QUESTION
                # =========================================

                else:

                    if analyzer is not None:

                        try:

                            analyzer.reset_question_metrics()

                        except Exception as error:

                            print(
                                "Could not reset "
                                f"visual metrics: {error}"
                            )

                    st.session_state.current_question = (
                        next_question
                    )

                    if st.session_state.voice_mode:

                        try:

                            speak_text(
                                next_question
                            )

                        except Exception:

                            pass

                    st.rerun()

    # =====================================================
    # LATEST ANALYSIS
    # =====================================================

    if st.session_state.last_analysis:

        st.divider()

        st.subheader(
            "📊 Latest Answer Evaluation"
        )

        analysis = (
            st.session_state.last_analysis
        )

        col1, col2, col3 = st.columns(3)

        with col1:

            st.metric(
                "Technical",
                analysis.get(
                    "technical_correctness",
                    0,
                ),
            )

            st.metric(
                "Depth",
                analysis.get(
                    "depth",
                    0,
                ),
            )

        with col2:

            st.metric(
                "Relevance",
                analysis.get(
                    "relevance",
                    0,
                ),
            )

            st.metric(
                "Logical Reasoning",
                analysis.get(
                    "logical_reasoning",
                    0,
                ),
            )

        with col3:

            st.metric(
                "Communication",
                analysis.get(
                    "communication",
                    0,
                ),
            )

            st.metric(
                "Overall",
                analysis.get(
                    "overall",
                    0,
                ),
            )

        st.write(
            "**Summary**"
        )

        st.write(
            analysis.get(
                "summary",
                "",
            )
        )

        strengths = analysis.get(
            "strengths",
            [],
        )

        if strengths:

            st.write(
                "**Strengths**"
            )

            for strength in strengths:

                st.write(
                    f"• {strength}"
                )

        improvements = analysis.get(
            "improvements",
            [],
        )

        if improvements:

            st.write(
                "**Areas for Improvement**"
            )

            for improvement in improvements:

                st.write(
                    f"• {improvement}"
                )


# =========================================================
# FINAL REPORT SCREEN
# =========================================================

if (
    st.session_state.interview_started
    and st.session_state.engine is not None
    and st.session_state.engine.is_finished()
):

    engine = (
        st.session_state.engine
    )

    st.divider()

    st.success(
        "🎉 Interview completed successfully!"
    )

    # =====================================================
    # GENERATE REPORT ONCE
    # =====================================================

    if (
        st.session_state.final_report_path
        is None
    ):

        try:

            report_data = (
                engine.generate_final_report()
            )

            report_generator = (
                ReportGenerator(
                    report_data
                )
            )

            json_path = (
                engine.save_final_report(
                    output_directory="reports"
                )
            )

            html_path = (
                report_generator.save_html(
                    directory="reports"
                )
            )

            st.session_state.final_report_path = (
                json_path
            )

            st.session_state.final_html_path = (
                html_path
            )

        except Exception as error:

            st.error(
                f"Could not generate final report: {error}"
            )

            report_data = (
                engine.generate_final_report()
            )

    else:

        report_data = (
            engine.generate_final_report()
        )

    # =====================================================
    # REPORT HEADER
    # =====================================================

    st.header(
        "📊 Final Interview Report"
    )

    candidate = report_data.get(
        "candidate",
        {}
    )

    performance = report_data.get(
        "overall_performance",
        {}
    )

    interview = report_data.get(
        "interview",
        {}
    )

    # -----------------------------------------------------
    # Safely extract report values
    # -----------------------------------------------------

    candidate_report_name = candidate.get(
        "name",
        "N/A"
    )

    average_score = performance.get(
        "average_score",
        0
    )

    questions_answered = interview.get(
        "questions_answered",
        0
    )

    total_questions_report = interview.get(
        "total_questions",
        0
    )

    col1, col2, col3, col4 = st.columns(4)

    with col1:

        st.metric(
            "Candidate",
            candidate_report_name
        )

    with col2:

        try:
            average_score_text = (
                f"{float(average_score):.1f} / 100"
            )
        except (
            TypeError,
            ValueError,
        ):
            average_score_text = (
                f"{average_score} / 100"
            )

        st.metric(
            "Average Score",
            average_score_text
        )

    with col3:

        st.metric(
            "Questions",
            f"{questions_answered} / "
            f"{total_questions_report}"
        )

    with col4:

        duration = interview.get(
            "duration_seconds"
        )

        if duration is not None:

            try:

                minutes = int(
                    float(duration) // 60
                )

                seconds = int(
                    float(duration) % 60
                )

                duration_text = (
                    f"{minutes}m {seconds}s"
                )

            except (
                TypeError,
                ValueError,
            ):

                duration_text = "N/A"

        else:

            duration_text = "N/A"

        st.metric(
            "Duration",
            duration_text
        )

    # =====================================================
    # CATEGORY SCORES
    # =====================================================

    st.subheader(
        "📈 Performance Breakdown"
    )

    category_scores = performance.get(
        "category_scores",
        {}
    )

    if category_scores:

        score_columns = st.columns(
            min(
                len(category_scores),
                3
            )
        )

        for index, (
            category,
            score
        ) in enumerate(
            category_scores.items()
        ):

            with score_columns[
                index % len(score_columns)
            ]:

                label = (
                    str(category)
                    .replace(
                        "_",
                        " "
                    )
                    .title()
                )

                try:

                    score_text = (
                        f"{float(score):.1f}"
                    )

                except (
                    TypeError,
                    ValueError,
                ):

                    score_text = str(score)

                st.metric(
                    label,
                    score_text
                )

    else:

        st.info(
            "No category scores were recorded."
        )

    # =====================================================
    # STRONGEST / WEAKEST
    # =====================================================

    col1, col2 = st.columns(2)

    with col1:

        st.success(
            "🏆 Strongest Area: "
            + str(
                performance.get(
                    "strongest_area",
                    "N/A"
                )
            )
        )

    with col2:

        st.warning(
            "🎯 Area to Improve: "
            + str(
                performance.get(
                    "weakest_area",
                    "N/A"
                )
            )
        )

    # =====================================================
    # RESUME
    # =====================================================

    st.subheader(
        "📄 Resume Information"
    )

    resume = report_data.get(
        "resume",
        {}
    )

    if resume:

        with st.expander(
            "View Resume Information",
            expanded=False
        ):

            st.write(
                "**Resume File:**",
                resume.get(
                    "file_name",
                    "N/A"
                )
            )

            st.write(
                "**Skills:**"
            )

            skills_list = resume.get(
                "skills",
                []
            )

            if isinstance(
                skills_list,
                list
            ):

                if skills_list:

                    st.write(
                        ", ".join(
                            str(skill)
                            for skill in skills_list
                        )
                    )

                else:

                    st.write(
                        "No skills extracted."
                    )

            elif skills_list:

                st.write(
                    str(skills_list)
                )

            else:

                st.write(
                    "No skills extracted."
                )

            for title, key in [
                (
                    "Summary",
                    "summary"
                ),
                (
                    "Projects",
                    "projects"
                ),
                (
                    "Experience",
                    "experience"
                ),
                (
                    "Education",
                    "education"
                ),
                (
                    "Certifications",
                    "certifications"
                ),
            ]:

                value = resume.get(
                    key,
                    ""
                )

                if value:

                    st.write(
                        f"**{title}:**"
                    )

                    st.write(
                        value
                    )

    else:

        st.info(
            "No resume information was included "
            "in the final report."
        )

    # =====================================================
    # VOICE SUMMARY
    # =====================================================

    st.subheader(
        "🎤 Voice & Transcript Summary"
    )

    voice = report_data.get(
        "voice_analysis",
        {}
    )

    col1, col2, col3 = st.columns(3)

    with col1:

        st.metric(
            "Speech Answers",
            voice.get(
                "speech_to_text_answers",
                0
            )
        )

    with col2:

        st.metric(
            "Typed Answers",
            voice.get(
                "typed_answers",
                0
            )
        )

    with col3:

        st.metric(
            "Voice Metrics",
            "Available"
            if voice.get(
                "voice_metrics_available",
                False
            )
            else "Not measured"
        )

    st.caption(
        "Speech answers are stored using the actual "
        "speech-to-text transcript."
    )

    # =====================================================
    # VISUAL SUMMARY
    # =====================================================

    st.subheader(
        "📷 Visual Session Summary"
    )

    visual = report_data.get(
        "visual_analysis",
        {}
    )

    if visual.get(
        "available",
        False
    ):

        visual_metrics = visual.get(
            "metrics",
            {}
        )

        col1, col2, col3 = st.columns(3)

        with col1:

            value = visual_metrics.get(
                "face_visibility_percentage"
            )

            if isinstance(
                value,
                (int, float)
            ):

                face_text = (
                    f"{value:.1f}%"
                )

            else:

                face_text = "N/A"

            st.metric(
                "Face Visible",
                face_text
            )

        with col2:

            value = visual_metrics.get(
                "centered_framing_percentage"
            )

            if isinstance(
                value,
                (int, float)
            ):

                framing_text = (
                    f"{value:.1f}%"
                )

            else:

                framing_text = "N/A"

            st.metric(
                "Centered Framing",
                framing_text
            )

        with col3:

            value = visual_metrics.get(
                "movement_percentage"
            )

            if isinstance(
                value,
                (int, float)
            ):

                movement_text = (
                    f"{value:.1f}%"
                )

            else:

                movement_text = "N/A"

            st.metric(
                "Movement",
                movement_text
            )

        st.caption(
            visual.get(
                "note",
                ""
            )
        )

    else:

        st.info(
            "📷 Visual analysis was not available "
            "for this interview. No visual score was "
            "invented or assigned."
        )

    # =====================================================
    # FINAL ASSESSMENT
    # =====================================================

    st.subheader(
        "🏆 Final Assessment"
    )

    assessment = report_data.get(
        "final_assessment",
        {}
    )

    st.info(
        assessment.get(
            "recommendation",
            ""
        )
    )

    col1, col2 = st.columns(2)

    with col1:

        st.write(
            "### 💪 Strengths"
        )

        strengths = assessment.get(
            "strengths",
            []
        )

        if strengths:

            for item in strengths:

                st.write(
                    f"• {item}"
                )

        else:

            st.write(
                "No strengths recorded."
            )

    with col2:

        st.write(
            "### 🎯 Areas for Improvement"
        )

        improvements = assessment.get(
            "areas_for_improvement",
            []
        )

        if improvements:

            for item in improvements:

                st.write(
                    f"• {item}"
                )

        else:

            st.write(
                "No improvement areas recorded."
            )

    # =====================================================
    # QUESTION HISTORY
    # =====================================================

    st.subheader(
        "📝 Question & Answer History"
    )

    history = report_data.get(
        "question_history",
        []
    )

    if history:

        for item in history:

            number = item.get(
                "question_number",
                ""
            )

            source = item.get(
                "answer_source",
                "typed"
            )

            source_label = (
                "🎤 Speech-to-Text"
                if source == "speech_to_text"
                else "⌨️ Typed"
            )

            with st.expander(
                f"Question {number} • {source_label}"
            ):

                st.write(
                    "**Question:**"
                )

                st.write(
                    item.get(
                        "question",
                        ""
                    )
                )

                st.write(
                    "**Candidate Answer:**"
                )

                st.write(
                    item.get(
                        "answer",
                        ""
                    )
                )

                st.write(
                    "**Response Time:**"
                )

                response_time = item.get(
                    "response_time_seconds"
                )

                if response_time is not None:

                    try:

                        st.write(
                            f"{float(response_time):.2f} seconds"
                        )

                    except (
                        TypeError,
                        ValueError,
                    ):

                        st.write(
                            "Not available"
                        )

                else:

                    st.write(
                        "Not available"
                    )

                analysis = item.get(
                    "analysis",
                    {}
                )

                overall_score = analysis.get(
                    "overall",
                    0
                )

                st.write(
                    "**Overall Score:** "
                    f"{overall_score} / 100"
                )

                visual_question = item.get(
                    "visual_metrics",
                    {}
                )

                if visual_question:

                    st.write(
                        "**Visual Metrics:**"
                    )

                    st.json(
                        visual_question
                    )

    else:

        st.info(
            "No question history was recorded."
        )

    # =====================================================
    # DOWNLOAD / OPEN REPORT
    # =====================================================

    st.divider()

    st.subheader(
        "💾 Saved Reports"
    )

    if (
        st.session_state.final_report_path
        and os.path.exists(
            st.session_state.final_report_path
        )
    ):

        with open(
            st.session_state.final_report_path,
            "rb"
        ) as file:

            st.download_button(
                "⬇️ Download JSON Report",
                data=file.read(),
                file_name=os.path.basename(
                    st.session_state.final_report_path
                ),
                mime="application/json",
                use_container_width=True
            )

    if (
        st.session_state.final_html_path
        and os.path.exists(
            st.session_state.final_html_path
        )
    ):

        with open(
            st.session_state.final_html_path,
            "rb"
        ) as file:

            st.download_button(
                "⬇️ Download Professional HTML Report",
                data=file.read(),
                file_name=os.path.basename(
                    st.session_state.final_html_path
                ),
                mime="text/html",
                use_container_width=True
            )

        st.success(
            "Professional HTML report generated successfully."
        )

    # =====================================================
    # NEW INTERVIEW
    # =====================================================

    st.divider()

    if st.button(
        "🔄 Start New Interview",
        use_container_width=True
    ):

        try:

            if (
                st.session_state.engine
                is not None
            ):

                st.session_state.engine.stop_visual_analysis()

        except Exception:

            pass

        st.session_state.engine = None

        st.session_state.current_question = None

        st.session_state.interview_started = False

        st.session_state.last_analysis = None

        st.session_state.voice_answer = ""

        st.session_state.visual_analyzer = None

        st.session_state.visual_mode = False

        st.session_state.final_report_path = None

        st.session_state.final_html_path = None

        st.session_state.resume_profile = {}

        st.session_state.resume_filename = None

        st.rerun()