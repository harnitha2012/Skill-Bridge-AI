import json
from google import genai
from config import GEMINI_API_KEY,DEMO_MODE

if not DEMO_MODE:

    client = genai.Client(
        api_key=GEMINI_API_KEY
    )

else:

    client = None

client = genai.Client(api_key=GEMINI_API_KEY)


ANSWER_ANALYSIS_PROMPT = """
You are an expert interview evaluator.

Evaluate a candidate's answer to an interview question.

You must assess the answer objectively.

Evaluate these dimensions:

1. Technical correctness
2. Relevance
3. Depth of understanding
4. Logical reasoning
5. Completeness
6. Communication quality

Each score must be from 0 to 100.

Important:

- Do not judge the candidate's personality.
- Do not make psychological diagnoses.
- Do not infer honesty or deception.
- Evaluate only the actual answer.
- Give concise, evidence-based feedback.
- Identify specific strengths.
- Identify specific areas for improvement.

Return ONLY valid JSON.

Use exactly this structure:

{
    "technical_correctness": 0,
    "relevance": 0,
    "depth": 0,
    "logical_reasoning": 0,
    "completeness": 0,
    "communication": 0,
    "overall": 0,
    "strengths": [],
    "improvements": [],
    "summary": ""
}
"""


def analyze_answer(
    question,
    answer,
    target_role,
    skills
):
    """
    Analyze one interview answer.
    """

    user_prompt = f"""
Target Role:
{target_role}

Relevant Skills:
{skills}

Interview Question:
{question}

Candidate Answer:
{answer}

Evaluate this answer according to the evaluation criteria.
Return ONLY JSON.
"""
    if DEMO_MODE:

        return analyze_demo_answer(
            question=question,
            answer=answer
        )
    response = client.interactions.create(
        model="gemini-3.6-flash",
        system_instruction=ANSWER_ANALYSIS_PROMPT,
        input=user_prompt,
        generation_config={
            "thinking_level": "low"
        }
    )

    result_text = response.output_text.strip()

    # Remove markdown code fences if the model adds them
    if result_text.startswith("```"):
        result_text = result_text.replace("```json", "")
        result_text = result_text.replace("```", "")
        result_text = result_text.strip()

    try:
        result = json.loads(result_text)
    except json.JSONDecodeError:
        raise ValueError(
            f"AI returned invalid JSON:\n{result_text}"
        )

    return result 




def analyze_demo_answer(
    question,
    answer
):
    """
    Local development analysis.

    This does NOT call Gemini.
    It allows the complete interview
    pipeline to be tested while the
    API is unavailable.
    """

    answer = answer.strip()

    if not answer:

        return {
            "technical_correctness": 0,
            "relevance": 0,
            "depth": 0,
            "logical_reasoning": 0,
            "completeness": 0,
            "communication": 0,
            "overall": 0,
            "strengths": [],
            "improvements": [
                "No answer was provided."
            ],
            "summary": (
                "The candidate did not provide an answer."
            )
        }

    # Simple development scoring.
    #
    # This is intentionally NOT presented as
    # real AI evaluation. It only lets us test
    # the application pipeline.

    word_count = len(
        answer.split()
    )

    if word_count < 10:

        score = 45

        strengths = [
            "The candidate attempted to answer."
        ]

        improvements = [
            "Provide a more detailed explanation.",
            "Include reasoning or examples.",
            "Explain the technical concepts clearly."
        ]

        summary = (
            "The answer is quite brief and "
            "needs more technical depth."
        )

    elif word_count < 30:

        score = 65

        strengths = [
            "The candidate addressed the question.",
            "The answer contains some relevant information."
        ]

        improvements = [
            "Add more technical detail.",
            "Explain the reasoning behind the answer.",
            "Include a practical example."
        ]

        summary = (
            "The answer is relevant but could "
            "be developed further."
        )

    else:

        score = 82

        strengths = [
            "The candidate provided a detailed response.",
            "The answer demonstrates an attempt "
            "to explain the reasoning."
        ]

        improvements = [
            "Provide a concrete real-world example.",
            "Make the explanation more structured."
        ]

        summary = (
            "The answer provides reasonable detail "
            "and demonstrates structured thinking."
        )

    return {
        "technical_correctness": score,
        "relevance": min(score + 5, 100),
        "depth": max(score - 3, 0),
        "logical_reasoning": max(score - 5, 0),
        "completeness": max(score - 2, 0),
        "communication": max(score - 4, 0),
        "overall": score,
        "strengths": strengths,
        "improvements": improvements,
        "summary": summary
    }

