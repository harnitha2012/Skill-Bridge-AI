# =========================================================
# SKILL GAP AI PROMPT
# =========================================================


def build_skill_gap_prompt(
    student_name,
    target_career,
    current_skills,
    skill_gap_results,
):
    """
    Build a structured Gemini prompt for Skill Gap Analysis.
    """

    skills_text = "\n".join(
        [
            f"- {skill}: {score}/100"
            for skill, score in current_skills.items()
        ]
    )


    gap_text = "\n".join(
        [
            (
                f"- {item.get('skill', 'Unknown')}: "
                f"Current={item.get('current', 0)}/100, "
                f"Required={item.get('required', 0)}/100, "
                f"Gap={item.get('gap', 0)}, "
                f"Priority={item.get('priority', 'Low')}"
            )
            for item in skill_gap_results
        ]
    )


    prompt = f"""
You are SkillBridge AI, an advanced career guidance
assistant for students.

Analyze the student's actual skill profile and the
calculated skill gaps provided below.

IMPORTANT RULES:

1. Do not invent skill scores.
2. Use the supplied current scores and required scores.
3. Do not change the calculated skill gaps.
4. Give practical advice suitable for a student.
5. Focus on the student's target career.
6. Clearly distinguish strengths from skill gaps.
7. Recommend what the student should learn next.
8. Do not guarantee employment or a job.
9. Keep the response professional, clear, and encouraging.

STUDENT INFORMATION

Student Name:
{student_name}

Target Career:
{target_career}


CURRENT SKILLS

{skills_text}


CALCULATED SKILL GAP RESULTS

{gap_text}


Return the analysis using exactly these sections:

## 🎯 Career Readiness Overview

Give a short assessment of the student's current
readiness for the target career.

## 💪 Current Strengths

Identify the student's strongest relevant skills.

## ⚠️ Skill Gaps

Explain the most important gaps using the supplied
numbers.

## 🚨 Priority Areas

List the skills the student should improve first
and explain why.

## 📚 Recommended Learning

Recommend practical topics, technologies, or concepts
the student should learn.

## 🛠️ Recommended Projects

Suggest 2 to 3 realistic projects that would help
develop the missing skills.

## 🗺️ Next Steps

Give a simple step-by-step action plan.

## 🌟 Final Guidance

Give a short encouraging conclusion about how the
student can progress toward the target career.
"""

# =========================================================
# SKILL GAP ANALYSIS PROMPT
# =========================================================

def build_skill_gap_prompt(
    student_name,
    target_career,
    current_skills,
    skill_gap_results,
):
    """
    Build a structured Gemini prompt for Skill Gap Analysis.
    """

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
    # CALCULATED SKILL GAPS
    # -----------------------------------------------------

    gaps_text = ""

    for item in skill_gap_results:

        skill = item.get(
            "skill",
            "Unknown Skill",
        )

        current = item.get(
            "current",
            0,
        )

        required = item.get(
            "required",
            0,
        )

        gap = item.get(
            "gap",
            0,
        )

        priority = item.get(
            "priority",
            "Medium",
        )

        status = item.get(
            "status",
            "Needs Improvement",
        )

        gaps_text += (
            f"- {skill}: "
            f"Current={current}/100, "
            f"Required={required}/100, "
            f"Gap={gap} points, "
            f"Priority={priority}, "
            f"Status={status}\n"
        )


    # -----------------------------------------------------
    # GEMINI PROMPT
    # -----------------------------------------------------

    prompt = f"""
You are SkillBridge AI, a professional career and
learning advisor.

Perform a structured Skill Gap Analysis for the student
below.

=========================================================
STUDENT PROFILE
=========================================================

Student Name:
{student_name}

Target Career:
{target_career}


=========================================================
CURRENT SKILLS
=========================================================

{skills_text}


=========================================================
CALCULATED SKILL GAPS
=========================================================

{gaps_text}


=========================================================
TASK
=========================================================

Analyze the student's current abilities against the
requirements of the target career.

Provide a clear and practical analysis.

Use exactly these sections:

## 🎯 Career Requirement

Explain the major skills normally needed for the
target career.

## 💪 Current Strengths

Identify the student's strongest skills based on the
provided scores.

## ⚠️ Skill Gaps

Identify the most important areas where the student
needs improvement.

## 🔴 High Priority Skills

Explain which skills should be improved first and why.

## 📚 Recommended Learning

Recommend specific topics the student should learn
for each important gap.

## 🛠️ Practical Projects

Suggest practical projects that help develop the
identified skills.

## 📈 Improvement Strategy

Explain how the student can gradually improve the
weak areas.

## 🚀 Career Readiness

Give an overall assessment of the student's current
career readiness.

## 🌟 Personalized Advice

Give concise, encouraging and realistic advice.

=========================================================
IMPORTANT RULES
=========================================================

1. Use the supplied skill scores.
2. Do not invent different scores.
3. Do not ignore the calculated skill gaps.
4. Prioritize the largest and highest-priority gaps.
5. Keep recommendations appropriate for a student.
6. Do not guarantee employment.
7. Give practical and achievable recommendations.
8. Do not simply repeat the input data.
9. Explain WHY each important gap matters.
10. Keep the response structured and easy to read.
"""

    return prompt.strip()
# =========================================================
# CAREER ROADMAP PROMPT
# =========================================================

def build_roadmap_prompt(
    student_name,
    target_career,
    current_skills,
    roadmap,
):
    """
    Build the Gemini prompt for the personalized
    career roadmap.
    """

    skills_text = "\n".join(
        f"- {skill}: {score}/100"
        for skill, score in current_skills.items()
    )

    phases_text = ""

    for phase in roadmap.get("phases", []):

        phases_text += f"""
Phase {phase.get("phase", "")}: {phase.get("title", "")}
Duration: {phase.get("duration", "")}
Priority: {phase.get("priority", "Medium")}
Skills: {", ".join(phase.get("skills", []))}
Topics: {", ".join(phase.get("topics", []))}
Project: {phase.get("project", "")}
"""

    return f"""
You are SkillBridge AI, a professional AI career mentor.

Create a personalized career roadmap for this student.

STUDENT
Name: {student_name}
Target Career: {target_career}

CURRENT SKILLS
{skills_text}

ROADMAP DATA
{phases_text}

Create a practical and realistic roadmap.

Use exactly these sections:

## 🎯 Career Goal

Explain the target career and the skills required.

## 📊 Current Skill Position

Explain the student's strengths and areas that need improvement.

## 🗺️ Personalized Learning Roadmap

For every phase include:

- Phase
- Duration
- Priority
- Skills to develop
- Topics to learn
- Recommended project
- Why the phase matters

## 📚 Learning Strategy

Explain how the student should learn and practice.

## 🛠️ Portfolio Projects

Explain how the projects demonstrate career-ready skills.

## 📅 Suggested Weekly Routine

Provide a realistic weekly learning routine.

## 🚀 Career Preparation

Explain preparation for:
- Resume
- GitHub
- Portfolio
- Future opportunities

## 🌟 Final Guidance

Give concise motivating guidance.

IMPORTANT:
- Use the supplied skill scores.
- Do not invent skill scores.
- Do not guarantee employment.
- Keep recommendations realistic for a student.
- Prioritize weak skills appropriately.
""".strip()