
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

ADVANCED_ANALYSIS_PROMPT = """

You are an advanced professional interview evaluator.

You are analyzing a completed job interview.

Your job is to produce a detailed but fair assessment
of the candidate based ONLY on the supplied interview data.

Do not invent information.

Do not make claims about personality, honesty, intelligence,
mental state, or confidence that cannot be directly supported
by the supplied data.

Visual information consists only of observable webcam signals.

Do not treat visual signals as proof of competence or personality.

Analyze:

1. Technical performance
2. Logical reasoning
3. Problem solving
4. Answer quality
5. Communication
6. Completeness
7. Resume alignment
8. Response timing
9. Visual observable signals
10. Overall interview performance

Compare the candidate's answers with:

- target role
- skills
- experience
- resume projects
- resume experience
- interview difficulty
- previous answers

Identify patterns across the complete interview.

Do not evaluate only the final answer.

Return the result as valid JSON.

Use exactly this structure:

{
    "overall_score": 0,

    "technical_performance": {
        "score": 0,
        "summary": "",
        "strengths": [],
        "improvements": []
    },

    "logical_reasoning": {
        "score": 0,
        "summary": "",
        "strengths": [],
        "improvements": []
    },

    "problem_solving": {
        "score": 0,
        "summary": "",
        "strengths": [],
        "improvements": []
    },

    "communication": {
        "score": 0,
        "summary": "",
        "strengths": [],
        "improvements": []
    },

    "answer_quality": {
        "score": 0,
        "summary": "",
        "strengths": [],
        "improvements": []
    },

    "resume_alignment": {
        "score": 0,
        "summary": "",
        "strengths": [],
        "improvements": []
    },

    "response_time_analysis": {
        "summary": "",
        "observations": [],
        "recommendations": []
    },

    "visual_analysis": {
        "summary": "",
        "face_visibility": "",
        "framing": "",
        "movement": "",
        "observable_posture_signal": "",
        "recommendations": []
    },

    "question_analysis": [],

    "overall_strengths": [],

    "areas_to_improve": [],

    "personalized_recommendations": [],

    "final_summary": ""
}

For question_analysis, create one object for every
interview question.

Each question object must contain:

{
    "question_number": 0,
    "question": "",
    "answer_summary": "",
    "performance_score": 0,
    "what_was_good": [],
    "what_could_improve": [],
    "recommended_better_approach": ""
}

Scores should normally be between 0 and 100.

Be specific and evidence-based.

Do not expose internal reasoning.
"""


# =========================================================
# DEMO ANALYSIS
# =========================================================

def generate_demo_analysis(
    history,
    visual_metrics=None,
    resume_profile=None,
    target_role="",
    skills=None,
    experience=""
):

    resume_profile = resume_profile or {}
    skills = skills or []

    # =====================================================
    # NO INTERVIEW DATA
    # =====================================================

    if not history:

        return {
            "overall_score": 0,

            "technical_performance": {
                "score": 0,
                "summary": "No interview answers were recorded.",
                "strengths": [],
                "improvements": []
            },

            "logical_reasoning": {
                "score": 0,
                "summary": "No interview answers were recorded.",
                "strengths": [],
                "improvements": []
            },

            "problem_solving": {
                "score": 0,
                "summary": "No interview answers were recorded.",
                "strengths": [],
                "improvements": []
            },

            "communication": {
                "score": 0,
                "summary": "No interview answers were recorded.",
                "strengths": [],
                "improvements": []
            },

            "answer_quality": {
                "score": 0,
                "summary": "No interview answers were recorded.",
                "strengths": [],
                "improvements": []
            },

            "resume_alignment": {
                "score": 0,
                "summary": "No interview answers were available for comparison.",
                "strengths": [],
                "improvements": []
            },

            "response_time_analysis": {
                "summary": "No response timing data available.",
                "observations": [],
                "recommendations": []
            },

            "visual_analysis": {
                "summary": "No webcam observations available.",
                "face_visibility": "0%",
                "framing": "0% centered",
                "movement": "0% movement activity",
                "observable_posture_signal": "No webcam data available.",
                "recommendations": []
            },

            "question_analysis": [],

            "overall_strengths": [],

            "areas_to_improve": [],

            "personalized_recommendations": [],

            "final_summary": "No interview data available."
        }


    # =====================================================
    # COLLECT SCORES
    # =====================================================

    scores = []

    technical_scores = []
    reasoning_scores = []
    communication_scores = []
    completeness_scores = []
    relevance_scores = []
    depth_scores = []

    question_analysis = []

    all_strengths = []
    all_improvements = []

    response_times = []


    # =====================================================
    # PROCESS EACH QUESTION
    # =====================================================

    for item in history:

        analysis = item.get(
            "analysis",
            {}
        )

        overall = analysis.get(
            "overall",
            50
        )

        technical = analysis.get(
            "technical_correctness",
            overall
        )

        reasoning = analysis.get(
            "logical_reasoning",
            overall
        )

        communication = analysis.get(
            "communication",
            overall
        )

        completeness = analysis.get(
            "completeness",
            overall
        )

        relevance = analysis.get(
            "relevance",
            overall
        )

        depth = analysis.get(
            "depth",
            overall
        )

        scores.append(overall)

        technical_scores.append(technical)
        reasoning_scores.append(reasoning)
        communication_scores.append(communication)
        completeness_scores.append(completeness)
        relevance_scores.append(relevance)
        depth_scores.append(depth)


        # -------------------------------------------------
        # STRENGTHS
        # -------------------------------------------------

        strengths = analysis.get(
            "strengths",
            []
        )

        improvements = analysis.get(
            "improvements",
            []
        )

        if strengths:
            all_strengths.extend(strengths)

        if improvements:
            all_improvements.extend(improvements)


        # -------------------------------------------------
        # RESPONSE TIME
        # -------------------------------------------------

        response_time = item.get(
            "response_time_seconds"
        )

        if response_time is not None:

            response_times.append(
                response_time
            )


        # -------------------------------------------------
        # QUESTION REPORT
        # -------------------------------------------------

        question_analysis.append({

            "question_number":
                item.get(
                    "question_number",
                    0
                ),

            "question":
                item.get(
                    "question",
                    ""
                ),

            "answer_summary":
                item.get(
                    "answer",
                    ""
                )[:200],

            "performance_score":
                overall,

            "what_was_good":
                strengths,

            "what_could_improve":
                improvements,

            "recommended_better_approach":
                analysis.get(
                    "summary",
                    "Provide a clearer and more detailed answer."
                )
        })


    # =====================================================
    # HELPER
    # =====================================================

    def average(values):

        if not values:
            return 50

        return round(
            sum(values) / len(values)
        )


    # =====================================================
    # CATEGORY SCORES
    # =====================================================

    overall = average(scores)

    technical_score = average(
        technical_scores
    )

    reasoning_score = average(
        reasoning_scores
    )

    communication_score = average(
        communication_scores
    )

    completeness_score = average(
        completeness_scores
    )

    answer_quality_score = round(
        (
            average(relevance_scores)
            + average(depth_scores)
            + completeness_score
        ) / 3
    )


    # =====================================================
    # REMOVE DUPLICATE FEEDBACK
    # =====================================================

    unique_strengths = list(
        dict.fromkeys(
            all_strengths
        )
    )

    unique_improvements = list(
        dict.fromkeys(
            all_improvements
        )
    )


    # =====================================================
    # RESUME ALIGNMENT
    # =====================================================

    resume_skills = resume_profile.get(
        "skills",
        []
    )

    resume_projects = resume_profile.get(
        "projects",
        ""
    )

    resume_experience = resume_profile.get(
        "experience",
        ""
    )


    resume_score = 50

    resume_strengths = []
    resume_improvements = []


    # Candidate has structured resume information
    if resume_profile:

        resume_score += 10

        resume_strengths.append(
            "Resume information was successfully incorporated into the interview."
        )


    # Skills available
    if resume_skills:

        resume_score += 10

        resume_strengths.append(
            f"Resume contains identified skills relevant to the candidate profile."
        )

    else:

        resume_improvements.append(
            "Add clearly structured technical skills to the resume."
        )


    # Projects available
    if resume_projects:

        resume_score += 10

        resume_strengths.append(
            "Resume contains project information that can be used to evaluate practical experience."
        )

    else:

        resume_improvements.append(
            "Include more detailed project descriptions and technical contributions."
        )


    # Experience available
    if resume_experience:

        resume_score += 10

        resume_strengths.append(
            "Resume contains experience information relevant to interview evaluation."
        )

    else:

        resume_improvements.append(
            "Provide clearer professional or practical experience details."
        )


    resume_score = min(
        resume_score,
        100
    )


    # =====================================================
    # RESPONSE TIME ANALYSIS
    # =====================================================

    response_observations = []
    response_recommendations = []

    if response_times:

        average_time = round(
            sum(response_times)
            / len(response_times),
            2
        )

        fastest = round(
            min(response_times),
            2
        )

        slowest = round(
            max(response_times),
            2
        )

        response_observations.append(
            f"Average response time: {average_time} seconds."
        )

        response_observations.append(
            f"Fastest response: {fastest} seconds."
        )

        response_observations.append(
            f"Longest response: {slowest} seconds."
        )


        if average_time < 3:

            response_recommendations.append(
                "Allow a little more time to structure technical answers before responding."
            )

        elif average_time > 60:

            response_recommendations.append(
                "Try to structure answers more efficiently and avoid excessively long pauses."
            )

        else:

            response_recommendations.append(
                "Response timing was recorded across the interview."
            )

        response_summary = (
            f"Average response time was {average_time} seconds."
        )

    else:

        response_summary = (
            "Response times were not available."
        )


    # =====================================================
    # VISUAL ANALYSIS
    # =====================================================

    visual = visual_metrics or {}

    face_visibility = visual.get(
        "face_visibility_percentage",
        0
    )

    framing = visual.get(
        "centered_framing_percentage",
        0
    )

    movement = visual.get(
        "movement_percentage",
        0
    )

    visual_recommendations = []


    if face_visibility < 70:

        visual_recommendations.append(
            "Keep your face visible in the webcam frame during the interview."
        )


    if framing < 70:

        visual_recommendations.append(
            "Adjust the camera so your face remains reasonably centered."
        )


    if not visual_recommendations:

        visual_recommendations.append(
            "Webcam framing and face visibility were generally maintained."
        )


    # =====================================================
    # PERSONALIZED RECOMMENDATIONS
    # =====================================================

    recommendations = []


    if technical_score < 60:

        recommendations.append(
            "Strengthen technical explanations by describing concepts, implementation choices, and examples."
        )

    elif technical_score < 80:

        recommendations.append(
            "Improve technical depth by including practical examples and explaining trade-offs."
        )

    else:

        recommendations.append(
            "Continue demonstrating technical knowledge with concrete implementation examples."
        )


    if reasoning_score < 60:

        recommendations.append(
            "Use a step-by-step approach when answering problem-solving and reasoning questions."
        )


    if communication_score < 60:

        recommendations.append(
            "Structure answers clearly using a beginning, explanation, and conclusion."
        )


    if completeness_score < 60:

        recommendations.append(
            "Avoid very short answers. Explain your reasoning and provide relevant examples."
        )


    if resume_projects:

        recommendations.append(
            "Prepare detailed explanations of your resume projects, including your specific contribution, technologies used, challenges, and results."
        )


    if resume_skills:

        recommendations.append(
            "Be prepared to demonstrate practical knowledge of the technologies listed in your resume."
        )


    # =====================================================
    # OVERALL STRENGTHS
    # =====================================================

    overall_strengths = unique_strengths[:5]

    if not overall_strengths:

        if technical_score >= 70:

            overall_strengths.append(
                "Demonstrated reasonable technical understanding."
            )

        if communication_score >= 70:

            overall_strengths.append(
                "Communicated answers clearly."
            )

        if not overall_strengths:

            overall_strengths.append(
                "Completed the interview and attempted the interview questions."
            )


    # =====================================================
    # AREAS TO IMPROVE
    # =====================================================

    areas_to_improve = unique_improvements[:5]

    if not areas_to_improve:

        if technical_score < 70:

            areas_to_improve.append(
                "Increase technical depth in answers."
            )

        if reasoning_score < 70:

            areas_to_improve.append(
                "Provide clearer step-by-step reasoning."
            )

        if communication_score < 70:

            areas_to_improve.append(
                "Improve answer structure and clarity."
            )


    # =====================================================
    # FINAL SUMMARY
    # =====================================================

    final_summary = (
        f"The interview produced an overall score of "
        f"{overall}/100. "
        f"Technical performance was {technical_score}/100, "
        f"logical reasoning was {reasoning_score}/100, "
        f"communication was {communication_score}/100, "
        f"and answer quality was {answer_quality_score}/100."
    )


    # =====================================================
    # FINAL RESULT
    # =====================================================

    return {

        "overall_score":
            overall,

        "technical_performance": {

            "score":
                technical_score,

            "summary":
                "Technical performance based on the recorded answer analyses.",

            "strengths":
                unique_strengths[:5],

            "improvements":
                unique_improvements[:5]
        },

        "logical_reasoning": {

            "score":
                reasoning_score,

            "summary":
                "Logical reasoning based on the candidate's recorded responses.",

            "strengths":
                [],

            "improvements":
                unique_improvements[:5]
        },

        "problem_solving": {

            "score":
                reasoning_score,

            "summary":
                "Problem-solving performance inferred from technical and reasoning responses.",

            "strengths":
                [],

            "improvements":
                unique_improvements[:5]
        },

        "communication": {

            "score":
                communication_score,

            "summary":
                "Communication score based on clarity and structure of recorded answers.",

            "strengths":
                [],

            "improvements":
                unique_improvements[:5]
        },

        "answer_quality": {

            "score":
                answer_quality_score,

            "summary":
                "Answer quality considers relevance, depth, and completeness.",

            "strengths":
                [],

            "improvements":
                unique_improvements[:5]
        },

        "resume_alignment": {

            "score":
                resume_score,

            "summary":
                f"Resume information was evaluated in the context of the {target_role} interview.",

            "strengths":
                resume_strengths,

            "improvements":
                resume_improvements
        },

        "response_time_analysis": {

            "summary":
                response_summary,

            "observations":
                response_observations,

            "recommendations":
                response_recommendations
        },

        "visual_analysis": {

            "summary":
                "Observable webcam signals collected during the interview.",

            "face_visibility":
                f"{face_visibility}%",

            "framing":
                f"{framing}% centered",

            "movement":
                f"{movement}% movement activity",

            "observable_posture_signal":
                "Based on webcam framing only.",

            "recommendations":
                visual_recommendations
        },

        "question_analysis":
            question_analysis,

        "overall_strengths":
            overall_strengths,

        "areas_to_improve":
            areas_to_improve,

        "personalized_recommendations":
            recommendations,

        "final_summary":
            final_summary
    }

# =========================================================
# FINAL ANALYSIS
# =========================================================

def generate_advanced_analysis(
    candidate_name,
    target_role,
    experience,
    skills,
    interview_type,
    difficulty,
    resume_profile,
    history,
    visual_metrics=None
):

    # =====================================================
    # DEMO MODE
    # =====================================================

    if DEMO_MODE:

        return generate_demo_analysis(
            history=history,
            visual_metrics=visual_metrics,
            resume_profile=resume_profile,
            target_role=target_role,
            skills=skills,
            experience=experience
        )


    # =====================================================
    # RESUME
    # =====================================================

    resume_text = f"""
Candidate:
{candidate_name}

Skills:
{resume_profile.get("skills", skills)}

Projects:
{resume_profile.get("projects", "")}

Experience:
{resume_profile.get("experience", experience)}

Education:
{resume_profile.get("education", "")}

Certifications:
{resume_profile.get("certifications", "")}
"""


    # =====================================================
    # INTERVIEW HISTORY
    # =====================================================

    history_text = ""

    for item in history:

        history_text += f"""

QUESTION {item.get("question_number", "")}

Question:
{item.get("question", "")}

Candidate Answer:
{item.get("answer", "")}

Answer Analysis:
{item.get("analysis", {})}

"""


    # =====================================================
    # VISUAL DATA
    # =====================================================

    visual_text = str(
        visual_metrics
        if visual_metrics
        else
        "No visual metrics available."
    )


    # =====================================================
    # FINAL INPUT
    # =====================================================

    input_text = f"""

CANDIDATE INFORMATION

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

Starting/Current Difficulty:
{difficulty}


RESUME

{resume_text}


INTERVIEW HISTORY

{history_text}


WEBCAM OBSERVATIONS

{visual_text}


Produce the complete final advanced interview analysis.
"""


    # =====================================================
    # GEMINI
    # =====================================================

    response = client.models.generate_content(

        model="gemini-3.6-flash",

        contents=input_text,

        config={
            "system_instruction":
                ADVANCED_ANALYSIS_PROMPT,

            "temperature":
                0.2
        }
    )


    # =====================================================
    # PARSE JSON
    # =====================================================

    import json

    text = response.text.strip()


    # Remove markdown fences if Gemini adds them

    if text.startswith("```json"):

        text = text[7:]

    elif text.startswith("```"):

        text = text[3:]


    if text.endswith("```"):

        text = text[:-3]


    text = text.strip()


    try:

        return json.loads(text)

    except json.JSONDecodeError:

        return {

            "overall_score": 0,

            "error":
                "The AI returned an invalid analysis format.",

            "raw_response":
                text
        }
