
import logging

from google import genai
from google.genai import types

from config import GEMINI_API_KEY, DEMO_MODE


logger = logging.getLogger(__name__)

# =========================================================
# CONFIGURATION
# =========================================================

GEMINI_MODEL = "gemini-3.6-flash"
GEMINI_TIMEOUT_MS = 45000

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
        logger.exception("Gemini client initialization failed.")
        client = None


# =========================================================
# GEMINI SYSTEM PROMPT
# =========================================================

INTERVIEWER_PROMPT = """
You are an advanced professional AI interviewer.

Conduct a realistic, adaptive job interview using the
candidate's resume, skills, experience and interview history.

RULES:

1. Ask only ONE question at a time.
2. Never provide the answer.
3. Never reveal scores or internal reasoning.
4. Never repeat a previous question.
5. Use the candidate's resume actively.
6. Ask about actual projects and technologies provided.
7. Never invent project details or experience.
8. Distinguish listed skills from demonstrated experience.
9. Use previous answers to guide the next question.
10. Strong answers should lead to deeper questions.
11. Weak answers should lead to simpler questions.
12. Mix technical, project-based, behavioural,
    situational and problem-solving questions.
13. Keep questions relevant to the target role.
14. Ask one primary topic per question.
15. Return ONLY the next interview question.
"""


# =========================================================
# GENERAL HELPERS
# =========================================================

def format_value(value):

    if value is None:
        return ""

    if isinstance(value, (list, tuple, set)):
        return ", ".join(str(item) for item in value)

    if isinstance(value, dict):
        return ", ".join(
            f"{key}: {val}"
            for key, val in value.items()
        )

    return str(value).strip()


def clean_question(question):

    question = str(question or "").strip()

    if (
        len(question) >= 2
        and question.startswith('"')
        and question.endswith('"')
    ):
        question = question[1:-1].strip()

    return question


def normalize_question(question):

    return " ".join(
        str(question or "").lower().split()
    ).rstrip("?!. ")


def get_previous_questions(history):

    return {
        normalize_question(item.get("question", ""))
        for item in (history or [])
        if isinstance(item, dict)
    }


def build_resume_context(resume_profile):

    if not resume_profile:
        return "No parsed resume information available."

    return f"""
Candidate summary:
{format_value(resume_profile.get("summary"))}

Resume skills:
{format_value(resume_profile.get("skills"))}

Projects:
{format_value(resume_profile.get("projects"))}

Experience:
{format_value(resume_profile.get("experience"))}

Education:
{format_value(resume_profile.get("education"))}

Certifications:
{format_value(resume_profile.get("certifications"))}
"""


def build_history_text(history):

    if not history:
        return "No previous interview questions."

    history_text = []

    for item in history[-8:]:

        if not isinstance(item, dict):
            continue

        history_text.append(
            f"""
Question: {item.get("question", "")}
Candidate answer: {item.get("answer", "")}
Answer analysis: {format_value(item.get("analysis", ""))}
"""
        )

    return "\n".join(history_text)


def get_skill_list(skills, resume_profile=None):

    collected = []

    if isinstance(skills, str):
        collected.extend(
            part.strip()
            for part in skills.replace(";", ",").split(",")
            if part.strip()
        )

    elif isinstance(skills, (list, tuple, set)):
        collected.extend(
            str(item).strip()
            for item in skills
            if str(item).strip()
        )

    if resume_profile:
        resume_skills = resume_profile.get("skills", [])

        if isinstance(resume_skills, str):
            collected.extend(
                part.strip()
                for part in resume_skills.replace(";", ",").split(",")
                if part.strip()
            )

        elif isinstance(resume_skills, (list, tuple, set)):
            collected.extend(
                str(item).strip()
                for item in resume_skills
                if str(item).strip()
            )

    # Remove duplicate skills while preserving order.
    result = []
    seen = set()

    for skill in collected:
        key = skill.lower()

        if key not in seen:
            seen.add(key)
            result.append(skill)

    return result


# =========================================================
# PERSONALIZED BACKUP QUESTION GENERATOR
# =========================================================

def generate_backup_question(
    target_role,
    experience,
    skills,
    interview_type,
    difficulty,
    history,
    resume_profile=None
):
    """
    Generates a role-and-skill-based backup question.

    This generator does not use Gemini.
    It uses the available candidate information.
    """

    role = (
        str(target_role).strip()
        if target_role
        else "the selected role"
    )

    experience_text = (
        str(experience).strip()
        if experience
        else "beginner"
    )

    skill_list = get_skill_list(
        skills,
        resume_profile
    )

    selected_skill = (
        skill_list[len(history or []) % len(skill_list)]
        if skill_list
        else "your technical skills"
    )

    projects = ""

    if resume_profile:
        projects = format_value(
            resume_profile.get("projects")
        )

    previous_questions = get_previous_questions(history)

    question_pool = []

    # -----------------------------------------------------
    # PROJECT-BASED QUESTIONS
    # -----------------------------------------------------

    if projects:

        question_pool.extend([
            (
                "Choose one project from your resume. "
                "What was your specific contribution to it?"
            ),
            (
                "Choose a project you have worked on. "
                "What was one technical challenge you faced "
                "and how did you approach solving it?"
            ),
            (
                "Looking at one of your resume projects, "
                "what would you improve if you developed it again?"
            ),
        ])

    # -----------------------------------------------------
    # SKILL-BASED QUESTIONS
    # -----------------------------------------------------

    question_pool.extend([
        (
            f"You have listed {selected_skill} among your skills. "
            f"How would you apply it in a real-world "
            f"{role} task?"
        ),
        (
            f"What is one common challenge when working with "
            f"{selected_skill}, and how would you solve it?"
        ),
        (
            f"How would you test whether a solution developed "
            f"using {selected_skill} is working correctly?"
        ),
    ])

    # -----------------------------------------------------
    # ROLE-BASED QUESTIONS
    # -----------------------------------------------------

    question_pool.extend([
        (
            f"What technical skills do you think are most "
            f"important for a {role}, and why?"
        ),
        (
            f"Imagine you are given an unfamiliar problem "
            f"in a {role} position. How would you approach it?"
        ),
        (
            f"How would you explain a technical concept "
            f"related to {role} to a non-technical person?"
        ),
    ])

    # -----------------------------------------------------
    # BEHAVIOURAL QUESTIONS
    # -----------------------------------------------------

    question_pool.extend([
        (
            "Tell me about a time you faced a difficult "
            "problem during your studies or project work. "
            "How did you handle it?"
        ),
        (
            "How do you respond when you receive feedback "
            "that requires you to improve your work?"
        ),
        (
            "Describe how you manage your time when working "
            "on multiple tasks with deadlines."
        ),
    ])

    # -----------------------------------------------------
    # SITUATIONAL AND GENERAL QUESTIONS
    # -----------------------------------------------------

    question_pool.extend([
        (
            f"Suppose a solution you developed as a "
            f"{role} suddenly stops working. "
            f"How would you investigate the issue?"
        ),
        (
            "How would you check the accuracy and reliability "
            "of a technical solution before presenting it?"
        ),
        (
            "What would you do if you were asked to use a "
            "technology you had never worked with before?"
        ),
    ])

    # -----------------------------------------------------
    # INTERVIEW TYPE PREFERENCE
    # -----------------------------------------------------

    interview_name = str(interview_type or "").lower()

    if "technical" in interview_name:
        preferred = [
            q for q in question_pool
            if selected_skill.lower() in q.lower()
            or "technical" in q.lower()
            or "solution" in q.lower()
        ]

    elif "behaviour" in interview_name or "behavior" in interview_name:
        preferred = [
            q for q in question_pool
            if any(word in q.lower() for word in [
                "time", "feedback", "manage"
            ])
        ]

    else:
        preferred = question_pool

    # -----------------------------------------------------
    # AVOID REPEATING QUESTIONS
    # -----------------------------------------------------

    available = [
        question for question in preferred
        if normalize_question(question)
        not in previous_questions
    ]

    if not available:
        available = [
            question for question in question_pool
            if normalize_question(question)
            not in previous_questions
        ]

    if not available:
        # Last-resort question if the candidate has completed
        # all available backup questions.
        available = [
            (
                f"What is one area you would like to improve "
                f"to become a stronger {role}, and what steps "
                f"would you take?"
            ),
            (
                f"How would you use your experience level "
                f"({experience_text}) to approach a new "
                f"challenge in {role}?"
            ),
        ]

    index = len(history or []) % len(available)

    question = available[index]

    logger.info(
        "PERSONALIZED_BACKUP_USED | Role=%s | Type=%s | "
        "Difficulty=%s | Skills=%s",
        role,
        interview_type,
        difficulty,
        selected_skill
    )

    return question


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

    return generate_backup_question(
        target_role=target_role,
        experience="Beginner",
        skills=skills,
        interview_type="Mixed",
        difficulty=difficulty,
        history=history,
        resume_profile=resume_profile
    )


# =========================================================
# MAIN QUESTION GENERATOR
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

    history = history or []

    # -----------------------------------------------------
    # DEMO MODE
    # -----------------------------------------------------

    if DEMO_MODE:

        logger.info("DEMO_MODE_ACTIVE")

        return generate_demo_question(
            target_role=target_role,
            skills=skills,
            difficulty=difficulty,
            history=history,
            resume_profile=resume_profile
        )

    # -----------------------------------------------------
    # CONFIGURATION CHECK
    # -----------------------------------------------------

    if not GEMINI_API_KEY:
        raise RuntimeError(
            "Gemini API key is missing. "
            "Check your Streamlit Cloud Secrets."
        )

    if client is None:
        raise RuntimeError(
            "Gemini client could not be initialized. "
            "Check your API configuration."
        )

    # -----------------------------------------------------
    # BUILD CANDIDATE CONTEXT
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

Target Role:
{target_role}

Experience:
{experience}

Skills:
{format_value(skills)}

Interview Type:
{interview_type}

Current Difficulty:
{difficulty}


RESUME INFORMATION

{resume_context}


PREVIOUS INTERVIEW HISTORY

{history_text}


TASK

Generate the next interview question.

Use the candidate's resume and previous answers.
Prefer actual project experience when available.
Choose one primary topic.
Adapt the difficulty to previous answers.
Do not invent experience.
Do not repeat previous questions.

Return ONLY one concise interview question.
"""

    # -----------------------------------------------------
    # GEMINI PRIMARY
    # -----------------------------------------------------

    try:

        interaction = client.interactions.create(
            model=GEMINI_MODEL,
            system_instruction=INTERVIEWER_PROMPT,
            input=user_context,
            generation_config={
                "thinking_level": "low"
            }
        )

        question = clean_question(
            interaction.output_text
        )

        if not question:
            raise RuntimeError(
                "Gemini returned an empty question."
            )

        if normalize_question(question) in get_previous_questions(history):
            raise RuntimeError(
                "Gemini generated a repeated question."
            )

        logger.info("GEMINI_QUESTION_GENERATED_SUCCESSFULLY")

        return question

    # -----------------------------------------------------
    # PERSONALIZED BACKUP
    # -----------------------------------------------------

    except Exception:

        logger.exception(
            "GEMINI_GENERATION_FAILED. "
            "Switching to personalized backup questions."
        )

        return generate_backup_question(
            target_role=target_role,
            experience=experience,
            skills=skills,
            interview_type=interview_type,
            difficulty=difficulty,
            history=history,
            resume_profile=resume_profile
        )
