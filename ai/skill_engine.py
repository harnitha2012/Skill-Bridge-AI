from scoring.skill_scoring import (
    score_all_skills,
    sort_by_skill_gap,
    get_high_priority_skills,
    get_strongest_skill,
    get_weakest_skill,
    calculate_overall_skill_readiness,
)


# =========================================================
# CAREER SKILL REQUIREMENTS
# =========================================================

CAREER_REQUIREMENTS = {

    "AI / Machine Learning Engineer": {

        "Python": 85,

        "SQL": 70,

        "Machine Learning": 90,

        "Data Analysis": 80,

        "Communication": 70,

        "Problem Solving": 85,
    },


    "Data Scientist": {

        "Python": 85,

        "SQL": 80,

        "Machine Learning": 85,

        "Data Analysis": 90,

        "Communication": 75,

        "Problem Solving": 85,
    },


    "Data Analyst": {

        "Python": 65,

        "SQL": 85,

        "Machine Learning": 50,

        "Data Analysis": 90,

        "Communication": 80,

        "Problem Solving": 75,
    },


    "Software Developer": {

        "Python": 80,

        "SQL": 65,

        "Machine Learning": 40,

        "Data Analysis": 55,

        "Communication": 75,

        "Problem Solving": 90,
    },


    "Web Developer": {

        "Python": 65,

        "SQL": 60,

        "Machine Learning": 30,

        "Data Analysis": 45,

        "Communication": 75,

        "Problem Solving": 80,
    },


    "Cybersecurity Analyst": {

        "Python": 75,

        "SQL": 70,

        "Machine Learning": 45,

        "Data Analysis": 70,

        "Communication": 75,

        "Problem Solving": 85,
    },
}


# =========================================================
# GET CAREER REQUIREMENTS
# =========================================================

def get_career_requirements(
    target_career,
):
    """
    Return the required skill levels for a career.

    If the career is not found, a balanced default
    requirement set is returned.
    """

    requirements = CAREER_REQUIREMENTS.get(
        target_career
    )

    if requirements is None:

        requirements = {

            "Python": 70,

            "SQL": 60,

            "Machine Learning": 60,

            "Data Analysis": 70,

            "Communication": 70,

            "Problem Solving": 75,
        }

    return requirements.copy()


# =========================================================
# ANALYZE SKILL GAP
# =========================================================

def analyze_skill_gap(
    current_skills,
    target_career,
):
    """
    Compare the student's current skills with the
    requirements of the selected career.

    Returns a list of structured skill-gap results.
    """

    if not isinstance(
        current_skills,
        dict,
    ):

        current_skills = {}


    required_skills = get_career_requirements(
        target_career
    )


    results = score_all_skills(
        current_skills=current_skills,
        required_skills=required_skills,
    )


    results = sort_by_skill_gap(
        results
    )


    return results


# =========================================================
# GET SKILL GAP SUMMARY
# =========================================================

def get_skill_gap_summary(
    current_skills,
    target_career,
):
    """
    Generate a structured summary of the student's
    skill-gap analysis.
    """

    results = analyze_skill_gap(
        current_skills,
        target_career,
    )


    high_priority = get_high_priority_skills(
        results
    )


    strongest = get_strongest_skill(
        results
    )


    weakest = get_weakest_skill(
        results
    )


    readiness = calculate_overall_skill_readiness(
        results
    )


    return {

        "target_career": target_career,

        "results": results,

        "high_priority_skills": high_priority,

        "strongest_skill": strongest,

        "weakest_skill": weakest,

        "overall_readiness": readiness,
    }


# =========================================================
# GET TOP SKILL GAPS
# =========================================================

def get_top_skill_gaps(
    current_skills,
    target_career,
    limit=3,
):
    """
    Return the largest skill gaps.
    """

    results = analyze_skill_gap(
        current_skills,
        target_career,
    )


    return results[
        :limit
    ]


# =========================================================
# GET RECOMMENDED SKILLS
# =========================================================

def get_recommended_skills(
    current_skills,
    target_career,
):
    """
    Return skills that should receive learning priority.
    """

    results = analyze_skill_gap(
        current_skills,
        target_career,
    )


    recommended = [

        item

        for item in results

        if item.get(
            "gap",
            0,
        ) > 0

    ]


    return recommended
