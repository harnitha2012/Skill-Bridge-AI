import os

import streamlit as st

from google import genai

from ai.prompts import (
    build_skill_gap_prompt,
    build_roadmap_prompt,
)


# =========================================================
# GEMINI CONFIGURATION
# =========================================================

DEFAULT_MODEL = "gemini-3.6-flash"


# =========================================================
# GET GEMINI API KEY
# =========================================================

def get_gemini_api_key():

    try:

        api_key = st.secrets.get(
            "GEMINI_API_KEY",
            "",
        )

        if api_key:

            return api_key

    except Exception:

        pass

    api_key = os.getenv(
        "GEMINI_API_KEY",
        "",
    )

    return api_key


# =========================================================
# CREATE GEMINI CLIENT
# =========================================================

def get_gemini_client():

    api_key = get_gemini_api_key()

    if not api_key:

        raise RuntimeError(
            "GEMINI_API_KEY was not found. "
            "Please add your Gemini API key to "
            ".streamlit/secrets.toml."
        )

    return genai.Client(
        api_key=api_key
    )


# =========================================================
# GENERATE TEXT
# =========================================================

def generate_text(
    prompt,
    model=DEFAULT_MODEL,
):

    if not prompt:

        raise ValueError(
            "Gemini prompt cannot be empty."
        )

    client = get_gemini_client()

    response = client.models.generate_content(
        model=model,
        contents=prompt,
    )

    if response is None:

        raise RuntimeError(
            "Gemini returned an empty response."
        )

    text = getattr(
        response,
        "text",
        None,
    )

    if not text:

        raise RuntimeError(
            "Gemini returned no text."
        )

    return text.strip()


# =========================================================
# GEMINI CONNECTION CHECK
# =========================================================

def test_gemini_connection():

    prompt = (
        "Reply with exactly this sentence: "
        "Gemini connection successful."
    )

    return generate_text(
        prompt
    )


# =========================================================
# GENERATE SKILL GAP ANALYSIS
# =========================================================

def generate_skill_gap_analysis(
    student_name,
    target_career,
    current_skills,
    skill_gap_results,
):
    """
    Generate a structured AI Skill Gap Analysis.
    """

    prompt = build_skill_gap_prompt(
        student_name=student_name,
        target_career=target_career,
        current_skills=current_skills,
        skill_gap_results=skill_gap_results,
    )

    return generate_text(
        prompt
    )


# =========================================================
# GENERATE CAREER ROADMAP
# =========================================================

def generate_career_roadmap(
    student_name,
    target_career,
    current_skills,
    roadmap,
):
    """
    Generate a personalized AI career roadmap.
    """

    prompt = build_roadmap_prompt(
        student_name=student_name,
        target_career=target_career,
        current_skills=current_skills,
        roadmap=roadmap,
    )

    return generate_text(
        prompt
    )


# =========================================================
# GENERATE MICRO-INTERNSHIP PLAN
# =========================================================

# =========================================================
# GENERATE MICRO-INTERNSHIP PLAN
# =========================================================

def generate_micro_internship_plan(
    student_name="Student",
    target_career="Other",
    current_skills=None,
    skill_gap_results=None,
):
    """
    Generate a practical micro-internship plan.

    current_skills is optional so existing project pages
    can call this function without causing an argument error.
    """

    if current_skills is None:

        current_skills = {
            "Python": 0,
            "SQL": 0,
            "Machine Learning": 0,
            "Data Analysis": 0,
            "Communication": 0,
            "Problem Solving": 0,
        }


    # -----------------------------------------------------
    # CURRENT SKILLS
    # -----------------------------------------------------

    skills_text = "\n".join(
        [
            f"- {skill}: {score}/100"
            for skill, score in current_skills.items()
        ]
    )


    # -----------------------------------------------------
    # SKILL GAPS
    # -----------------------------------------------------

    gaps_text = ""

    if skill_gap_results:

        for item in skill_gap_results:

            gaps_text += (
                f"- {item.get('skill', '')}: "
                f"Current {item.get('current', 0)}/100, "
                f"Required {item.get('required', 0)}/100, "
                f"Gap {item.get('gap', 0)} points, "
                f"Priority {item.get('priority', 'Medium')}\n"
            )


    # -----------------------------------------------------
    # PROMPT
    # -----------------------------------------------------

    prompt = f"""
You are SkillBridge AI, a professional career mentor.

Create a practical micro-internship learning experience
for a student preparing for a target career.

STUDENT
Name: {student_name}

TARGET CAREER
{target_career}

CURRENT SKILLS
{skills_text}

SKILL GAPS
{gaps_text}

Create a realistic short-term practical experience.

Use these sections:

## 🎯 Micro-Internship Goal

## 📅 Duration

Recommend a realistic duration.

## 🗓️ Weekly Plan

Break the experience into weekly activities.

## 🛠️ Practical Tasks

Give concrete tasks the student can complete.

## 📚 Skills Practiced

List the technical and soft skills developed.

## 📦 Final Deliverable

Describe the final project or portfolio output.

## 🏆 Portfolio Evidence

Explain what the student can demonstrate after completion.

## 🌟 Career Benefit

Explain how this experience supports the target career.

IMPORTANT:
- Keep the experience suitable for a student.
- Make tasks practical and achievable.
- Use the supplied skill information when available.
- Do not guarantee employment.
- Do not claim this is an official employment opportunity.
"""

    return generate_text(
        prompt
    )

