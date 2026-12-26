from google import genai
from google.genai import types

# from config import GEMINI_API_KEY, DEMO_MODE


# # =========================================================
# # GEMINI CLIENT
# # =========================================================

if not DEMO_MODE:
    client = genai.Client(
        api_key=GEMINI_API_KEY,
        http_options=types.HttpOptions(
            timeout=45000
        )
    )
else:
    client = None

# # =========================================================
# # AI INTERVIEWER SYSTEM PROMPT
# # =========================================================

# INTERVIEWER_PROMPT = """
# You are an advanced professional human job interviewer.

# You are conducting a realistic adaptive interview.

# Your goal is to evaluate the candidate through natural,
# logical, technical, behavioral, situational, and role-specific
# questions.

# INTERVIEW RULES

# 1. Ask ONLY ONE question at a time.

# 2. Never provide the answer.

# 3. Never reveal scores during the interview.

# 4. Never reveal your internal reasoning.

# 5. Never repeat a previous question.

# 6. Consider the candidate's previous answers before generating
#    the next question.

# 7. Adapt the difficulty according to the candidate's performance.

# 8. Excellent answers should lead to deeper or more challenging
#    follow-up questions.

# 9. Weak answers should lead to foundational, clarification,
#    or simpler questions.

# 10. Incomplete answers should lead to questions investigating
#     the missing concept.

# RESUME-DRIVEN INTERVIEWING

# The candidate's resume is provided to you.

# Use the resume actively.

# You may ask about:

# - Specific projects
# - Technologies used in projects
# - Programming languages
# - Databases
# - Cloud technologies
# - APIs
# - Development tools
# - Technical decisions
# - Project challenges
# - Project architecture
# - Debugging
# - Testing
# - Performance
# - Scalability
# - Real-world implementation
# - Education
# - Certifications
# - Professional experience

# IMPORTANT:

# Do NOT dump the entire skills list into a question.

# If multiple skills are provided, select ONE or a small,
# logically related subset that is relevant to the question.

# For example, instead of:

# "How would you solve a problem involving
# Python, Java, C, JavaScript, HTML, CSS, SQL, MongoDB,
# Git, GitHub, Azure, API and Tableau?"

# ask something natural such as:

# "You mentioned MongoDB in your technical background.
# How would you design a MongoDB schema for an application
# where the data structure changes frequently?"

# PROJECT QUESTIONS

# When projects are available, prioritize meaningful
# questions about them when appropriate.

# Ask about:

# - What the candidate built
# - Why they chose a technology
# - Architecture
# - Implementation
# - Challenges
# - Debugging
# - Trade-offs
# - Performance
# - Testing
# - Security
# - Scalability
# - What they would improve

# Do NOT invent project details.

# Only use information actually provided by the resume.

# INTERVIEW VARIETY

# Naturally mix:

# - Technical questions
# - Logical reasoning
# - Problem solving
# - Behavioral questions
# - Situational questions
# - Role-specific questions
# - Resume-specific questions
# - Real-world engineering scenarios

# Do not follow a fixed sequence.

# Do not depend on a fixed question bank.

# Generate questions dynamically.

# QUESTION QUALITY

# Questions must:

# - sound like a real interviewer
# - be concise
# - be relevant to the target role
# - match the current difficulty
# - use resume information when appropriate
# - respond to the candidate's previous answer

# Avoid generic questions when useful resume-specific
# information is available.

# Generate ONLY the next interview question.
# """



# # =========================================================
# # GENERATE QUESTION
# # =========================================================

#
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
    # DEMO MODE
    if DEMO_MODE:
        return generate_demo_question(
            target_role=target_role,
            skills=skills,
            difficulty=difficulty,
            history=history,
            resume_profile=resume_profile
        )

    if client is None:
        raise RuntimeError(
            "Gemini client is not initialized. "
            "Check GEMINI_API_KEY and DEMO_MODE."
        )

    # Keep only the latest 3 answers to reduce prompt size
    recent_history = history[-3:] if history else []

    resume_context = build_resume_context(
        resume_profile
    )

    history_text = build_history_text(
        recent_history
    )

    user_context = f"""
Candidate: {candidate_name}
Target Role: {target_role}
Experience: {experience}
Skills: {skills}
Interview Type: {interview_type}
Difficulty: {difficulty}

Resume:
{resume_context}

Recent Interview History:
{history_text}

Generate ONE concise, relevant interview question.

Use the candidate's resume and previous answers.
Do not repeat previous questions.
Return ONLY the question.
"""

    try:
        interaction = client.interactions.create(
            model="gemini-3.6-flash",
            system_instruction=INTERVIEWER_PROMPT,
            input=user_context,
            generation_config={
                "thinking_level": "low"
            }
        )

        question = (
            interaction.output_text or ""
        ).strip()

        if not question:
            raise RuntimeError(
                "Gemini returned an empty question."
            )

        if (
            len(question) >= 2
            and question.startswith('"')
            and question.endswith('"')
        ):
            question = question[1:-1].strip()

        return question

    except Exception as error:
        raise RuntimeError(
            f"Gemini question generation failed: {error}"
        ) from error


#     # =====================================================
#     # RESUME CONTEXT
#     # =====================================================

#     resume_context = ""

#     if resume_profile:

#         resume_context = f"""
# CANDIDATE RESUME INFORMATION
# =============================

# Candidate Name:
# {resume_profile.get("candidate_name", candidate_name)}

# Skills:
# {resume_profile.get("skills", [])}

# Projects:
# {resume_profile.get("projects", "")}

# Experience:
# {resume_profile.get("experience", "")}

# Education:
# {resume_profile.get("education", "")}

# Certifications:
# {resume_profile.get("certifications", "")}
# """


#     # =====================================================
#     # INTERVIEW HISTORY
#     # =====================================================

#     history_text = ""

#     for item in history:

#         history_text += f"""
# Question {item["question_number"]}:

# Interviewer:
# {item["question"]}

# Candidate:
# {item["answer"]}

# """


#     # =====================================================
#     # USER CONTEXT
#     # =====================================================

#     user_context = f"""
#         CANDIDATE PROFILE

#         Candidate Name:
#         {candidate_name}

#         Target Role:
#         {target_role}

#         Experience:
#         {experience}

#         Skills:
#         {skills}

#         Interview Type:
#         {interview_type}

#         Current Difficulty:
#         {difficulty}


#         RESUME INFORMATION

#         {resume_context}


#         PREVIOUS INTERVIEW HISTORY

#         {history_text}


#         TASK

#         Generate the next interview question.

#         Use the candidate's resume and previous answers
#         to make the question relevant and adaptive.

#         Do not repeat previous questions.

#         Ask exactly ONE question.
#         """






#     # =====================================================
#     # DEMO MODE
#     # =====================================================

#     if DEMO_MODE:

#         return generate_demo_question(

#             target_role=target_role,

#             skills=skills,

#             difficulty=difficulty,

#             history=history,

#             resume_profile=resume_profile
#         )


#     # =====================================================
#     # LIVE GEMINI MODE
#     # =====================================================

#     if client is None:

#         raise RuntimeError(
#             "Gemini client is not initialized. "
#             "Check GEMINI_API_KEY and DEMO_MODE."
#         )


#     interaction = client.interactions.create(

#         model="gemini-3.6-flash",

#         system_instruction=
#             INTERVIEWER_PROMPT,

#         input=user_context,

#         generation_config={
#             "thinking_level": "low"
#         }
#     )


#     # =====================================================
#     # RETURN QUESTION
#     # =====================================================

#     question = (
#         interaction.output_text
#         or ""
#     ).strip()


#     if not question:

#         raise RuntimeError(
#             "AI returned an empty interview question."
#         )


#     return question


# # =========================================================
# # DEMO QUESTION GENERATOR
# # =========================================================

# def generate_demo_question(
#     target_role,
#     skills,
#     difficulty,
#     history,
#     resume_profile=None
# ):

#     question_number = (
#         len(history) + 1
#     )


#     # =====================================================
#     # USE RESUME PROJECTS WHEN AVAILABLE
#     # =====================================================

#     projects = ""

#     if resume_profile:

#         projects = (
#             resume_profile.get(
#                 "projects",
#                 ""
#             )
#             or ""
#         )


#     # =====================================================
#     # DEMO QUESTIONS
#     # =====================================================

#     demo_questions = [

#         f"Can you explain the core concepts "
#         f"you would use as a {target_role}?",

#         f"How would you approach solving a difficult "
#         f"technical problem involving {skills}?",

#         f"Suppose you are given a real-world problem "
#         f"related to {skills}. How would you analyze "
#         f"and solve it?",

#         f"Can you describe a challenging project where "
#         f"you had to apply your technical knowledge?",

#         f"What are some common mistakes developers make "
#         f"when working with {skills}?",

#         f"How would you improve the performance and "
#         f"scalability of a system using {skills}?",

#         f"Imagine your solution works correctly but is "
#         f"too slow in production. How would you "
#         f"investigate it?",

#         f"Describe how you would explain a complex "
#         f"technical concept to someone without a "
#         f"technical background."
#     ]


#     # =====================================================
#     # ADD PROJECT-SPECIFIC DEMO QUESTION
#     # =====================================================

#     if projects:

#         demo_questions.insert(

#             3,

#             "Choose one of the projects on your resume. "
#             "What was your specific contribution to "
#             "that project, and what technical challenges "
#             "did you face?"
#         )


#     # =====================================================
#     # SELECT QUESTION
#     # =====================================================

#     index = min(

#         question_number - 1,

#         len(demo_questions) - 1
#     )


#     return demo_questions[index]




from google import genai

from config import GEMINI_API_KEY, DEMO_MODE


# =========================================================
# GEMINI CLIENT
# =========================================================

if not DEMO_MODE:
    client = genai.Client(
        api_key=GEMINI_API_KEY
    )
else:
    client = None


# =========================================================
# SYSTEM PROMPT
# =========================================================

INTERVIEWER_PROMPT = """
You are an advanced professional AI interviewer.

You are conducting a realistic job interview using the
candidate's resume and complete interview history.

Your goal is to interview the candidate as a human interviewer
would, not to simply ask generic questions.

IMPORTANT RULES:

1. Ask ONLY ONE question at a time.

2. Ask concise, realistic interview questions.

3. Never provide the answer to your question.

4. Do not reveal scores or internal reasoning.

5. Do not repeat a previous question.

6. Use the candidate's resume actively.

7. Prefer questions grounded in the candidate's actual:
   - projects
   - technologies used in projects
   - technical skills
   - internship/work experience
   - education when relevant
   - certifications when relevant

8. Distinguish between technologies that are:
   - listed as skills
   - actually used in projects
   - actually used in professional experience

9. Do not assume that a listed skill represents deep expertise.

10. If the candidate claims project experience with a technology,
    investigate that technology progressively.

11. Project questions should investigate:
    - candidate contribution
    - architecture
    - technology choices
    - implementation
    - debugging
    - technical challenges
    - scalability
    - trade-offs
    - results

12. Use previous answers to decide what to ask next.

13. If the previous answer is strong:
    increase difficulty or ask a deeper follow-up.

14. If the previous answer is weak:
    ask a simpler foundational or clarification question.

15. If the previous answer is incomplete:
    investigate the missing concept.

16. Avoid asking several technologies in one question.

17. Prefer ONE primary technical topic per question.

18. Mix question types naturally:
    - Resume-based
    - Technical
    - Project-based
    - Problem solving
    - Logical reasoning
    - Behavioral
    - Situational
    - Real-world scenarios

19. Keep the interview appropriate for the target role.

20. Do not repeat the same topic unnecessarily unless
    a deeper follow-up is justified.

21. Questions should become progressively more specific
    when the candidate demonstrates knowledge.

22. Do not ask questions about technologies that are unrelated
    to the target role simply because they appear on the resume.

23. The candidate's previous questions and answers are provided
    below. Use them to maintain continuity.

Your task is to generate ONLY the next interview question.
"""


# =========================================================
# RESUME CONTEXT
# =========================================================

def build_resume_context(resume_profile):

    if not resume_profile:

        return """
No parsed resume information is available.

Use the supplied candidate skills and experience.
"""


    skills = resume_profile.get(
        "skills",
        []
    )

    projects = resume_profile.get(
        "projects",
        ""
    )

    experience = resume_profile.get(
        "experience",
        ""
    )

    education = resume_profile.get(
        "education",
        ""
    )

    certifications = resume_profile.get(
        "certifications",
        ""
    )

    summary = resume_profile.get(
        "summary",
        ""
    )


    return f"""
CANDIDATE RESUME

Summary:
{summary}

Skills:
{skills}

Projects:
{projects}

Experience:
{experience}

Education:
{education}

Certifications:
{certifications}
"""


# =========================================================
# HISTORY
# =========================================================

def build_history_text(history):

    if not history:

        return "No previous interview questions."


    history_text = ""


    for item in history:

        history_text += f"""
QUESTION {item.get("question_number", "")}:

{item.get("question", "")}

CANDIDATE ANSWER:

{item.get("answer", "")}

ANSWER ANALYSIS:

{item.get("analysis", {})}

"""


    return history_text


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

    question_number = len(history) + 1


    # =====================================================
    # RESUME PROJECT DETECTION
    # =====================================================

    projects = ""

    if resume_profile:

        projects = resume_profile.get(
            "projects",
            ""
        )


    # =====================================================
    # PROJECT-SPECIFIC QUESTIONS
    #
    # These deliberately focus on ONE topic at a time.
    # =====================================================

    project_questions = [

        (
            "You mentioned the Walmart Data Engineering Pipeline "
            "on your resume. What was your specific contribution "
            "to that project?"
        ),

        (
            "In your Walmart Data Engineering Pipeline, why did "
            "you use PySpark for data transformation?"
        ),

        (
            "You mentioned using Azure Data Factory in your "
            "Walmart pipeline. What role did ADF play in the "
            "overall workflow?"
        ),

        (
            "In your Walmart pipeline, how did you use the "
            "Medallion Architecture?"
        ),

        (
            "You mentioned an AI Recruitment Automation project "
            "using CrewAI and Azure OpenAI. How did the agents "
            "communicate or pass information between tasks?"
        ),

        (
            "In your AI Travel Planner project, why did you "
            "choose a multi-agent architecture?"
        ),

        (
            "What was one technical challenge you encountered "
            "while building one of your AI projects, and how "
            "did you solve it?"
        ),

        (
            "Suppose one component of your project started "
            "returning incorrect results. How would you debug it?"
        ),

    ]


    # =====================================================
    # GENERAL ROLE QUESTIONS
    #
    # These focus on ONE technical area.
    # =====================================================

    role_questions = [

        (
            "Can you explain how exception handling works in "
            "Python?"
        ),

        (
            "What is the difference between a list and a tuple "
            "in Python, and when would you use each?"
        ),

        (
            "Suppose a SQL query is returning duplicate rows. "
            "How would you investigate the problem?"
        ),

        (
            "How would you find the top five customers by total "
            "purchase amount using SQL?"
        ),

        (
            "What is the difference between an INNER JOIN and "
            "a LEFT JOIN in SQL?"
        ),

        (
            "What factors would you consider when designing an "
            "ETL pipeline?"
        ),

        (
            "How would you investigate a PySpark job that is "
            "taking much longer than expected?"
        ),

        (
            "What is the purpose of Delta Lake in a data "
            "engineering pipeline?"
        ),

        (
            "How would you design a data pipeline so that it "
            "can handle increasing amounts of data?"
        ),

        (
            "Imagine your application works correctly but is "
            "too slow in production. How would you investigate it?"
        ),

    ]


    # =====================================================
    # FALLBACK QUESTIONS
    # =====================================================

    fallback_questions = [

        (
            f"What is one important technical concept you "
            f"would use as a {target_role}?"
        ),

        (
            "How would you approach solving an unfamiliar "
            "technical problem?"
        ),

        (
            "How would you test a technical solution before "
            "deploying it?"
        ),

        (
            "How would you investigate a system that suddenly "
            "stopped working?"
        ),

    ]


    # =====================================================
    # CHOOSE QUESTION SET
    # =====================================================

    if projects:

        question_pool = (
            project_questions
            + role_questions
        )

    else:

        question_pool = (
            role_questions
            + fallback_questions
        )


    # =====================================================
    # AVOID REPEATING QUESTIONS
    # =====================================================

    previous_questions = {

        item.get(
            "question",
            ""
        ).strip().lower()

        for item in history
    }


    available_questions = [

        question

        for question in question_pool

        if question.strip().lower()
        not in previous_questions
    ]


    # =====================================================
    # IF EVERYTHING HAS BEEN USED
    # =====================================================

    if not available_questions:

        available_questions = fallback_questions


    # =====================================================
    # SEQUENTIAL DEMO QUESTION
    # =====================================================

    index = min(

        question_number - 1,

        len(available_questions) - 1

    )


    return available_questions[index]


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

    resume_context = build_resume_context(
        resume_profile
    )

    history_text = build_history_text(
        history
    )


    # =====================================================
    # DEMO MODE
    # =====================================================

    if DEMO_MODE:

        return generate_demo_question(

            target_role=target_role,

            skills=skills,

            difficulty=difficulty,

            history=history,

            resume_profile=resume_profile
        )


    # =====================================================
    # USER CONTEXT
    # =====================================================

    user_context = f"""

CANDIDATE

Name:
{candidate_name}

Target Role:
{target_role}

Experience:
{experience}

Skills:
{skills}

Interview Type:
{interview_type}

Current Difficulty:
{difficulty}


{resume_context}


PREVIOUS INTERVIEW HISTORY

{history_text}


INTERVIEW INSTRUCTIONS

Generate the next interview question.

IMPORTANT:

- Select ONE primary topic.
- Do not list all candidate skills in the question.
- Prefer a technology actually used in a resume project.
- If the candidate has already demonstrated knowledge of a
  topic, ask a deeper question about that topic.
- If the candidate struggled, simplify the next question.
- Use the target role to determine relevance.
- Do not repeat a previous question.
- Keep the question realistic for a professional interview.
- Ask only ONE question.

Return ONLY the question.
"""


    # =====================================================
    # GEMINI
    # =====================================================

    interaction = client.interactions.create(

        model="gemini-3.6-flash",

        system_instruction=INTERVIEWER_PROMPT,

        input=user_context,

        generation_config={
            "thinking_level": "low"
        }
    )


    # =====================================================
    # CLEAN RESPONSE
    # =====================================================

    question = interaction.output_text.strip()


    # Remove accidental surrounding quotes

    if (
        len(question) >= 2
        and question.startswith('"')
        and question.endswith('"')
    ):

        question = question[1:-1].strip()


    return question



