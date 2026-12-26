
from datetime import datetime
import json
import os


class SessionRecorder:
    """
    Stores all information generated during
    one interview session.

    This is intentionally independent from
    Gemini so it can later store:

    - interview answers
    - response timing
    - speech information
    - posture data
    - gesture data
    - eye-gaze data
    - final analysis
    """

    def __init__(
        self,
        candidate_name,
        target_role,
        experience,
        skills,
        interview_type,
        difficulty,
        total_questions
    ):

        self.session = {

            "session_id": datetime.now().strftime(
                "%Y%m%d_%H%M%S"
            ),

            "candidate": {
                "name": candidate_name,
                "target_role": target_role,
                "experience": experience,
                "skills": skills
            },

            "interview": {
                "type": interview_type,
                "starting_difficulty": difficulty,
                "total_questions": total_questions
            },

            "questions": [],

            "session_metrics": {},

            "advanced_analysis": {},

            "started_at": datetime.now().isoformat(),

            "ended_at": None
        }


    # ========================================================
    # QUESTION
    # ========================================================

    def add_question(
        self,
        question_number,
        question,
        difficulty
    ):

        question_data = {

            "question_number": question_number,

            "question": question,

            "difficulty": difficulty,

            "asked_at": datetime.now().isoformat(),

            "answer": None,

            "analysis": None,

            "response_time_seconds": None,

            "voice_metrics": {},

            "visual_metrics": {}
        }

        self.session["questions"].append(
            question_data
        )


    # ========================================================
    # ANSWER
    # ========================================================

    def add_answer(
        self,
        question_number,
        answer,
        analysis,
        response_time_seconds=None
    ):

        for item in self.session["questions"]:

            if (
                item["question_number"]
                == question_number
            ):

                item["answer"] = answer

                item["analysis"] = analysis

                item["response_time_seconds"] = (
                    response_time_seconds
                )

                item["answered_at"] = (
                    datetime.now().isoformat()
                )

                return


    # ========================================================
    # VOICE METRICS
    # ========================================================

    def add_voice_metrics(
        self,
        question_number,
        metrics
    ):

        for item in self.session["questions"]:

            if (
                item["question_number"]
                == question_number
            ):

                item["voice_metrics"] = metrics

                return


    # ========================================================
    # VISUAL METRICS
    # ========================================================

    def add_visual_metrics(
        self,
        question_number,
        metrics
    ):

        for item in self.session["questions"]:

            if (
                item["question_number"]
                == question_number
            ):

                item["visual_metrics"] = metrics

                return


    # ========================================================
    # FINAL ANALYSIS
    # ========================================================

    def set_advanced_analysis(
        self,
        analysis
    ):

        self.session[
            "advanced_analysis"
        ] = analysis


    # ========================================================
    # SESSION METRICS
    # ========================================================

    def set_session_metrics(
        self,
        metrics
    ):

        self.session[
            "session_metrics"
        ] = metrics


    # ========================================================
    # END SESSION
    # ========================================================

    def end_session(self):

        self.session["ended_at"] = (
            datetime.now().isoformat()
        )


    # ========================================================
    # GET SESSION
    # ========================================================

    def get_session(self):

        return self.session


    # ========================================================
    # SAVE SESSION
    # ========================================================

    def save(
        self,
        directory="data/sessions"
    ):

        os.makedirs(
            directory,
            exist_ok=True
        )

        filename = (
            f"session_"
            f"{self.session['session_id']}.json"
        )

        filepath = os.path.join(
            directory,
            filename
        )

        with open(
            filepath,
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                self.session,
                file,
                indent=4,
                ensure_ascii=False
            )

        return filepath

