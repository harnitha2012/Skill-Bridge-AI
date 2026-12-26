# =========================================================
# SKILL SCORING ENGINE
# SkillBridge AI
# =========================================================


# =========================================================
# CALCULATE SKILL GAP
# =========================================================

def calculate_skill_gap(
    current_score,
    required_score,
):
    """
    Calculate the difference between the required
    skill level and the student's current skill level.
    """

    current_score = float(current_score)

    required_score = float(required_score)

    gap = required_score - current_score

    if gap < 0:
        gap = 0

    return round(gap, 2)


# =========================================================
# CALCULATE SKILL PERCENTAGE
# =========================================================

def calculate_skill_percentage(
    current_score,
    required_score,
):
    """
    Calculate how much of the required skill level
    the student has already achieved.
    """

    current_score = float(current_score)

    required_score = float(required_score)

    if required_score <= 0:
        return 100.0

    percentage = (
        current_score /
        required_score
    ) * 100

    percentage = min(
        max(percentage, 0),
        100,
    )

    return round(
        percentage,
        2,
    )


# =========================================================
# DETERMINE PRIORITY
# =========================================================

def determine_skill_priority(
    gap,
):
    """
    Determine the priority of a skill based on
    the size of the skill gap.
    """

    gap = float(gap)

    if gap >= 30:

        return "High"

    if gap >= 15:

        return "Medium"

    return "Low"


# =========================================================
# CREATE SKILL RESULT
# =========================================================

def score_skill(
    skill_name,
    current_score,
    required_score,
):
    """
    Create a complete scoring result for one skill.
    """

    current_score = float(
        current_score
    )

    required_score = float(
        required_score
    )

    gap = calculate_skill_gap(
        current_score,
        required_score,
    )

    percentage = calculate_skill_percentage(
        current_score,
        required_score,
    )

    priority = determine_skill_priority(
        gap
    )

    return {
        "skill": skill_name,
        "current": round(
            current_score,
            2,
        ),
        "required": round(
            required_score,
            2,
        ),
        "gap": gap,
        "percentage": percentage,
        "priority": priority,
    }


# =========================================================
# SCORE ALL SKILLS
# =========================================================

def score_all_skills(
    current_skills,
    required_skills,
):
    """
    Compare all current student skills with
    the required career skills.

    current_skills example:

    {
        "Python": 70,
        "SQL": 50,
        "Machine Learning": 40
    }

    required_skills example:

    {
        "Python": 85,
        "SQL": 70,
        "Machine Learning": 85
    }
    """

    results = []

    for skill_name, required_score in required_skills.items():

        current_score = current_skills.get(
            skill_name,
            0,
        )

        result = score_skill(
            skill_name=skill_name,
            current_score=current_score,
            required_score=required_score,
        )

        results.append(
            result
        )

    return results


# =========================================================
# SORT SKILLS BY GAP
# =========================================================

def sort_by_skill_gap(
    skill_results,
):
    """
    Sort skills from the largest gap
    to the smallest gap.
    """

    return sorted(
        skill_results,
        key=lambda item: item.get(
            "gap",
            0,
        ),
        reverse=True,
    )


# =========================================================
# GET HIGH PRIORITY SKILLS
# =========================================================

def get_high_priority_skills(
    skill_results,
):
    """
    Return only skills that need high-priority attention.
    """

    return [
        item
        for item in skill_results
        if item.get("priority") == "High"
    ]


# =========================================================
# GET STRONGEST SKILL
# =========================================================

def get_strongest_skill(
    skill_results,
):
    """
    Find the skill with the highest current score.
    """

    if not skill_results:
        return None

    return max(
        skill_results,
        key=lambda item: item.get(
            "current",
            0,
        ),
    )


# =========================================================
# GET WEAKEST SKILL
# =========================================================

def get_weakest_skill(
    skill_results,
):
    """
    Find the skill with the largest gap.
    """

    if not skill_results:
        return None

    return max(
        skill_results,
        key=lambda item: item.get(
            "gap",
            0,
        ),
    )


# =========================================================
# OVERALL SKILL READINESS
# =========================================================

def calculate_overall_skill_readiness(
    skill_results,
):
    """
    Calculate the overall percentage of required
    skill levels achieved by the student.
    """

    if not skill_results:
        return 0.0

    total_percentage = sum(
        item.get(
            "percentage",
            0,
        )
        for item in skill_results
    )

    readiness = (
        total_percentage /
        len(skill_results)
    )

    readiness = min(
        max(readiness, 0),
        100,
    )

    return round(
        readiness,
        2,
    )