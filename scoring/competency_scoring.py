from typing import Dict, List


# =========================================================
# CAREER READINESS SCORE
# =========================================================

def calculate_career_readiness(
    skill_gap_results: List[Dict],
) -> float:

    if not skill_gap_results:
        return 0.0

    total_current = sum(
        item.get("current", 0)
        for item in skill_gap_results
    )

    total_required = sum(
        item.get("required", 0)
        for item in skill_gap_results
    )

    if total_required == 0:
        return 0.0

    score = (
        total_current / total_required
    ) * 100

    return round(
        min(score, 100),
        1,
    )


# =========================================================
# SKILL MASTERY
# =========================================================

def calculate_skill_mastery(
    current_skills: Dict[str, int],
) -> Dict[str, float]:

    mastery = {}

    for skill, score in current_skills.items():

        mastery[skill] = round(
            min(max(score, 0), 100),
            1,
        )

    return mastery


# =========================================================
# COMPLETED PROJECT SCORE
# =========================================================

def calculate_project_progress(
    completed_projects: int,
    total_projects: int,
) -> float:

    if total_projects <= 0:
        return 0.0

    progress = (
        completed_projects /
        total_projects
    ) * 100

    return round(
        min(progress, 100),
        1,
    )


# =========================================================
# OVERALL PROGRESS
# =========================================================

def calculate_overall_progress(
    career_readiness: float,
    project_progress: float,
) -> float:

    overall = (
        career_readiness * 0.7
        +
        project_progress * 0.3
    )

    return round(
        min(overall, 100),
        1,
    )


# =========================================================
# READINESS LEVEL
# =========================================================

def get_readiness_level(
    score: float,
) -> str:

    if score >= 80:
        return "Career Ready"

    if score >= 65:
        return "Almost Ready"

    if score >= 45:
        return "Developing"

    return "Foundation Stage"


# =========================================================
# SKILL STATUS
# =========================================================

def get_skill_status(
    score: float,
) -> str:

    if score >= 80:
        return "Strong"

    if score >= 60:
        return "Developing"

    if score >= 40:
        return "Needs Practice"

    return "Needs Improvement"