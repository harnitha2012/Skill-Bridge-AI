from google import genai
from google.genai import types
import streamlit as st
import json


# ============================================================
# SKILL BRIDGE AI
# GEMINI SERVICE
# STRUCTURED SKILL GAP ANALYSIS
# ============================================================


MODEL_NAME = "gemini-3.6-flash"


# ============================================================
# GET GEMINI CLIENT
# ============================================================

def get_gemini_client():

    api_key = st.secrets.get("GEMINI_API_KEY")

    if not api_key:
        raise ValueError(
            "GEMINI_API_KEY was not found in "
            ".streamlit/secrets.toml"
        )

    return genai.Client(
        api_key=api_key
    )


# ============================================================
# ANALYZE CAREER PROFILE
# ============================================================

def analyze_profile(profile):

    client = get_gemini_client()


    # --------------------------------------------------------
    # READ PROFILE
    # --------------------------------------------------------

    full_name = profile.get(
        "full_name",
        ""
    )

    education = profile.get(
        "education",
        ""
    )

    current_role = profile.get(
        "current_role",
        ""
    )

    experience = profile.get(
        "experience",
        ""
    )

    skills = profile.get(
        "skills",
        ""
    )

    target_career = profile.get(
        "target_career",
        ""
    )

    career_goal = profile.get(
        "career_goal",
        ""
    )


    # --------------------------------------------------------
    # PROMPT
    # --------------------------------------------------------

    prompt = f"""
You are Skill Bridge AI, a professional career intelligence
system.

Analyze the user's current career profile against their
target career.

USER PROFILE

Name:
{full_name}

Education:
{education}

Current Role:
{current_role}

Experience:
{experience}

Current Skills:
{skills}

Target Career:
{target_career}

Career Goal:
{career_goal}


YOUR TASK

Perform a realistic skill gap analysis.

You must:

1. Identify the user's existing strengths.
2. Identify skills that are missing or need improvement.
3. Compare the user's skills against the typical requirements
   of the target career.
4. Assign each skill gap a priority:
   - High
   - Medium
   - Low
5. Explain why each missing skill matters.
6. Recommend practical actions to develop each missing skill.
7. Give an overall career-readiness score from 0 to 100.
8. Give a concise professional summary.
9. Recommend the first three actions the user should take.


IMPORTANT RULES

- Do not invent skills that the user did not provide.
- Do not invent qualifications.
- Do not assume professional experience that was not provided.
- Be realistic for the user's experience level.
- Focus specifically on the target career.
- If information is missing, state that it is missing.
- Prioritize practical career development.


Return ONLY JSON matching the requested schema.
"""


    # --------------------------------------------------------
    # STRUCTURED OUTPUT SCHEMA
    # --------------------------------------------------------

    response_schema = {
        "type": "object",

        "properties": {

            "career_readiness_score": {
                "type": "integer",
                "description": (
                    "Overall career readiness score "
                    "from 0 to 100."
                ),
            },

            "overall_summary": {
                "type": "string",
                "description": (
                    "Professional summary of the user's "
                    "current position and career gap."
                ),
            },

            "current_strengths": {
                "type": "array",
                "items": {
                    "type": "string"
                },
                "description": (
                    "Skills or strengths the user already "
                    "appears to have."
                ),
            },

            "skill_gaps": {
                "type": "array",
                "items": {
                    "type": "object",

                    "properties": {

                        "skill": {
                            "type": "string"
                        },

                        "priority": {
                            "type": "string",
                            "enum": [
                                "High",
                                "Medium",
                                "Low"
                            ]
                        },

                        "reason": {
                            "type": "string"
                        },

                        "recommended_action": {
                            "type": "string"
                        },

                    },

                    "required": [
                        "skill",
                        "priority",
                        "reason",
                        "recommended_action"
                    ],
                },
            },

            "first_three_actions": {
                "type": "array",
                "items": {
                    "type": "string"
                },
                "description": (
                    "The first three practical actions "
                    "the user should take."
                ),
            },

            "career_direction": {
                "type": "string",
                "description": (
                    "Concise recommendation about the "
                    "user's career direction."
                ),
            },

        },

        "required": [
            "career_readiness_score",
            "overall_summary",
            "current_strengths",
            "skill_gaps",
            "first_three_actions",
            "career_direction"
        ],
    }


    # --------------------------------------------------------
    # GEMINI REQUEST
    # --------------------------------------------------------

    response = client.models.generate_content(

        model=MODEL_NAME,

        contents=prompt,

        config=types.GenerateContentConfig(

            response_mime_type="application/json",

            response_schema=response_schema,

            temperature=0.2,
        ),
    )


    # --------------------------------------------------------
    # CHECK RESPONSE
    # --------------------------------------------------------

    if not response.text:

        raise ValueError(
            "Gemini returned an empty response."
        )


    # --------------------------------------------------------
    # CONVERT JSON
    # --------------------------------------------------------

    try:

        result = json.loads(
            response.text
        )

    except json.JSONDecodeError as error:

        raise ValueError(
            "Gemini returned invalid JSON."
        ) from error


    return result