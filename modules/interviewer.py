
import logging
import json
import time

from google import genai
from google.genai import types

from config import GEMINI_API_KEY, DEMO_MODE


# =========================================================
# CONFIGURATION AND LOGGING
# =========================================================

logger = logging.getLogger(__name__)

MODEL_NAME = "gemini-3.8-flash"
GEMINI_TIMEOUT_MS = 45000
MAX_HISTORY_ITEMS = 8

client = None

if not DEMO_MODE and GEMINI_API_KEY:
    try:
        client = genai.Client(
            api_key=GEMINI_API_KEY,
            http_options=types.HttpOptions(
                timeout=GEMINI_TIMEOUT_MS
            )
        )
        logger.info("Gemini interviewer client initialized.")

    except Exception:
        logger.exception(
            "Failed to initialize Gemini interviewer client."
        )


# =========================================================
# SYSTEM PROMPT
# =========================================================

INTERVIEWER_PROMPT = """
You are an advanced professional AI interviewer.

Conduct a realistic adaptive interview using the candidate's
profile, resume, target role, and previous answers.

RULES:

1. Ask exactly ONE interview question at a time.
2. Never provide the answer.
3. Never reveal scores or internal reasoning.
4. Never repeat a previous question.
5. Use the candidate's actual resume information.
6. Do not invent projects, employers, technologies, or experience.
7. Distinguish between listed skills and skills demonstrated
   through actual projects or work.
8. Prefer meaningful questions about actual projects.
9. Ask about contribution, architecture, implementation,
   debugging, challenges, trade-offs, and improvements.
10. Use previous answers to adapt the next question.
11. Strong answers should lead to deeper questions.
12. Weak answers should lead to simpler or foundational questions.
13. Incomplete answers should lead to clarification questions.
14. Focus on one primary technical topic per question.
15. Mix technical, behavioral, situational, and problem-solving
    questions naturally.
16. Keep questions relevant to the target role and difficulty.
17. Do not ask about unrelated technologies.
18. Avoid unnecessary repetition of topics.

Return ONLY the next interview question.
"""


# =========================================================
# SAFE VALUE FORMATTING
# =========================================================

def format_context_value(value):
    """Convert profile information into readable text."""

    if value is None:
        return "Not provided"

    if isinstance(value, (dict, list, tuple)):
        try:
            return json.dumps(
                value,
                ensure_ascii=False,
                default=str
            )
        except (TypeError, ValueError):
            return str(value)

    return str(value)


# =========================================================
# RESUME CONTEXT
# =========================================================

def build_resume_context(resume_profile):

    if not isinstance(resume_profile, dict) or not resume_profile:
        return "No parsed resume information is available."

    fields = [
        ("Summary", "summary"),
        ("Skills", "skills"),
        ("Projects", "projects"),
        ("Experience", "experience"),
        ("Education", "education"),
        ("Certifications", "certifications"),
    ]

    sections = []

    for label, key in fields:
        value = resume_profile.get(key)

        if value:
            sections.append(
                f"{label}:\n{format_context_value(value)}"
            )

    if not sections:
        return "No detailed resume information is available."

    return "\n\n".join(sections)


# =========================================================
# INTERVIEW HISTORY
# =========================================================

def build_history_text(history):

    if not history:
        return "No previous interview questions."

    sections = []

    # Recent history is sufficient for continuity.
    recent_history = history[-MAX_HISTORY_ITEMS:]

    for item in recent_history:

        if not isinstance(item, dict):
            continue

        sections.append(
            f"""
Question {item.get("question_number", "")}:
{item.get("question", "")}

Candidate answer:
{item.get("answer", "")}

Answer analysis:
{format_context_value(item.get("analysis", {}))}
"""
        )

    return "\n".join(sections)


# =========================================================
# DUPLICATE QUESTION CHECK
# =========================================================

def is_duplicate_question(question, history):

    normalized = " ".join(
        question.lower().strip().split()
    ).rstrip("?.!")

    for item in history:

        previous = " ".join(
            str(item.get("question", "")).lower().strip().split()
        ).rstrip("?.!")

        if normalized and normalized == previous:
            return True

    return False


# =========================================================
# DEMO QUESTION GENERATOR
# =========================================================

def generate_demo_question(
    target_role,
    skills,
    difficulty,
    history,
    resume_profile=None
):

    previous_questions = {
        " ".join(
            str(item.get("question", "")).lower().split()
        ).rstrip("?.!")
        for item in history
    }

    projects = ""

    if isinstance(resume_profile, dict):
        projects = resume_profile.get("projects", "")

    if isinstance(projects, list):
        has_projects = bool(projects)
    else:
        has_projects = bool(str(projects).strip())

    question_pool = []

    if has_projects:
        question_pool.extend([
            "Choose one project from your resume. What was your specific contribution?",
            "What was the most challenging technical decision you made in one of your projects?",
            "How did you test and validate the results of one of your projects?",
            "What would you improve if you rebuilt one of your projects today?",
            "How did you investigate and resolve a technical issue during development?",
        ])

    question_pool.extend([
        f"What technical concept is especially important for a {target_role}, and why?",
        "How would you approach solving an unfamiliar technical problem?",
        "How would you test a technical solution before deployment?",
        "How would you investigate an application that suddenly stopped working?",
        "What factors would you consider when improving application performance?",
        "How would you explain a complex technical concept to a non-technical person?",
        "Describe a situation where you had to learn a new technology to complete a task.",
        "How would you handle a technical task when the requirements are unclear?",
        "How would you identify the cause of unexpected results in a software application?",
        "What steps would you take to make a technical solution more reliable?",
    ])

    available = [
        question for question in question_pool
        if " ".join(question.lower().split()).rstrip("?.!")
        not in previous_questions
    ]

    if not available:
        raise RuntimeError(
            "The demo question pool is exhausted. "
            "Please start a new interview."
        )

    question = available[0]

    logger.info(
        "Generated demo interview question %s.",
        len(history) + 1
    )

    return question


# =========================================================
# GENERATE QUESTION
# =========================================================

def generate_question(
    candidate_name,
    target_role,
    experience,
    skills,
    interview_type,
    difficulty,
    history,
    resume_profile=None
):
    """
    Generate one adaptive interview question.

    Raises a clear exception when Gemini fails.
    Does not silently replace a failed live AI request
    with a demo question.
    """

    history = history or []

    logger.info(
        "Starting question generation. Question number: %s",
        len(history) + 1
    )

    # -----------------------------------------------------
    # DEMO MODE
    # -----------------------------------------------------

    if DEMO_MODE:

        return generate_demo_question(
            target_role=target_role,
            skills=skills,
            difficulty=difficulty,
            history=history,
            resume_profile=resume_profile
        )

    # -----------------------------------------------------
    # CHECK GEMINI CLIENT
    # -----------------------------------------------------

    if client is None:

        logger.error(
            "Gemini client unavailable. Check API key and configuration."
        )

        raise RuntimeError(
            "Gemini is unavailable. Please check your API key "
            "and application configuration."
        )

    # -----------------------------------------------------
    # BUILD PROMPT
    # -----------------------------------------------------

    resume_context = build_resume_context(
        resume_profile
    )

    history_text = build_history_text(
        history
    )

    user_context = f"""
CANDIDATE PROFILE

Name:
{candidate_name}

Target role:
{target_role}

Experience:
{experience}

Skills:
{format_context_value(skills)}

Interview type:
{interview_type}

Current difficulty:
{difficulty}


RESUME INFORMATION

{resume_context}


PREVIOUS INTERVIEW HISTORY

{history_text}


YOUR TASK

Generate the next interview question.

Use the candidate's actual resume and previous answers.

Adapt the question to the candidate's demonstrated knowledge.

Do not invent resume details.

Do not repeat previous questions.

Ask exactly ONE concise question.

Return ONLY the question.
"""

    # -----------------------------------------------------
    # GEMINI REQUEST
    # -----------------------------------------------------

    start_time = time.monotonic()

    try:

        logger.info(
            "Sending question-generation request to Gemini."
        )

        interaction = client.interactions.create(
            model=MODEL_NAME,
            system_instruction=INTERVIEWER_PROMPT,
            input=user_context,
            generation_config={
                "thinking_level": "low"
            }
        )

        elapsed = time.monotonic() - start_time

        question = (
            getattr(interaction, "output_text", None) or ""
        ).strip()

        # Remove accidental surrounding quotation marks.
        if (
            len(question) >= 2
            and question.startswith('"')
            and question.endswith('"')
        ):
            question = question[1:-1].strip()

        if not question:

            logger.error(
                "Gemini returned an empty interview question."
            )

            raise RuntimeError(
                "Gemini returned an empty question. "
                "Please try again."
            )

        if is_duplicate_question(question, history):

            logger.warning(
                "Gemini generated a repeated interview question."
            )

            raise RuntimeError(
                "Gemini generated a repeated question. "
                "Please try generating again."
            )

        logger.info(
            "Gemini question generated successfully in %.2f seconds.",
            elapsed
        )

        return question

    except Exception as exc:

        elapsed = time.monotonic() - start_time

        logger.exception(
            "Gemini question generation failed after %.2f seconds.",
            elapsed
        )

        if isinstance(exc, RuntimeError):
            raise

        raise RuntimeError(
            "Unable to generate the interview question. "
            "Please check your internet connection and Gemini "
            "API configuration, then try again."
        ) from exc
