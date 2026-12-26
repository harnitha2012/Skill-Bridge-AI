from typing import Dict, List


# =========================================================
# MICRO-INTERNSHIP TEMPLATES
# =========================================================

MICRO_INTERNSHIPS = {
    "Python": {
        "title": "Python Automation Mini Project",
        "description": (
            "Build a small Python application that solves "
            "a practical everyday problem."
        ),
        "duration": "3-5 days",
        "difficulty": "Beginner",
        "skills": [
            "Python",
            "Problem Solving",
            "Programming Logic",
        ],
        "deliverables": [
            "Python source code",
            "README file",
            "Screenshots of the application",
            "Short project explanation",
        ],
    },

    "SQL": {
        "title": "Student Database Analysis",
        "description": (
            "Create a small database and use SQL queries "
            "to analyze student-related data."
        ),
        "duration": "3-5 days",
        "difficulty": "Beginner",
        "skills": [
            "SQL",
            "Data Analysis",
            "Problem Solving",
        ],
        "deliverables": [
            "Database schema",
            "SQL queries",
            "Analysis results",
            "Short report",
        ],
    },

    "Machine Learning": {
        "title": "Machine Learning Prediction Project",
        "description": (
            "Build a beginner-friendly machine learning "
            "model that predicts an outcome from a dataset."
        ),
        "duration": "5-7 days",
        "difficulty": "Intermediate",
        "skills": [
            "Python",
            "Machine Learning",
            "Data Analysis",
        ],
        "deliverables": [
            "Dataset",
            "Jupyter notebook or Python code",
            "Trained model",
            "Model evaluation",
            "Project report",
        ],
    },

    "Data Analysis": {
        "title": "Data Analysis Challenge",
        "description": (
            "Analyze a real-world dataset and communicate "
            "the important findings using visualizations."
        ),
        "duration": "3-5 days",
        "difficulty": "Beginner",
        "skills": [
            "Python",
            "Data Analysis",
            "Data Visualization",
        ],
        "deliverables": [
            "Cleaned dataset",
            "Analysis notebook",
            "Charts",
            "Key findings",
            "Final presentation",
        ],
    },

    "Communication": {
        "title": "Technical Presentation Challenge",
        "description": (
            "Research a technology topic and create a "
            "short technical presentation for beginners."
        ),
        "duration": "2-3 days",
        "difficulty": "Beginner",
        "skills": [
            "Communication",
            "Research",
            "Presentation",
        ],
        "deliverables": [
            "Presentation slides",
            "Speaker notes",
            "Short recorded explanation",
            "Reflection",
        ],
    },

    "Problem Solving": {
        "title": "Algorithmic Problem Solving Challenge",
        "description": (
            "Solve a collection of programming problems "
            "and document the reasoning behind each solution."
        ),
        "duration": "3-5 days",
        "difficulty": "Intermediate",
        "skills": [
            "Problem Solving",
            "Algorithms",
            "Programming",
        ],
        "deliverables": [
            "Problem solutions",
            "Algorithm explanations",
            "Complexity analysis",
            "Final reflection",
        ],
    },
}


# =========================================================
# GET INTERNSHIP FOR SKILL
# =========================================================

def get_internship_for_skill(
    skill: str,
) -> Dict:

    return MICRO_INTERNSHIPS.get(
        skill,
        {
            "title": "Career Skill Practice Project",
            "description": (
                "Complete a practical project related "
                "to your target career."
            ),
            "duration": "3-5 days",
            "difficulty": "Beginner",
            "skills": [skill],
            "deliverables": [
                "Project code or work",
                "Documentation",
                "Screenshots",
                "Final reflection",
            ],
        },
    )


# =========================================================
# GENERATE MICRO-INTERNSHIPS
# =========================================================

def generate_micro_internships(
    skill_gap_results: List[Dict],
) -> List[Dict]:

    internships = []

    for item in skill_gap_results:

        if item["gap"] <= 0:
            continue

        internship = get_internship_for_skill(
            item["skill"]
        )

        internship_copy = dict(
            internship
        )

        internship_copy["target_skill"] = (
            item["skill"]
        )

        internship_copy["skill_gap"] = (
            item["gap"]
        )

        internship_copy["priority"] = (
            item["priority"]
        )

        internships.append(
            internship_copy
        )


    internships.sort(
        key=lambda item: item["skill_gap"],
        reverse=True,
    )

    return internships