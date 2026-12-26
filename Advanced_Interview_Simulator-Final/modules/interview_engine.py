# from modules.interviewer import generate_question
# from modules.answer_analyzer import analyze_answer
# import time
# from modules.session_recorder import SessionRecorder

# class InterviewEngine:

#     def __init__(
#         self,
#         candidate_name,
#         target_role,
#         experience,
#         skills,
#         interview_type,
#         difficulty,
#         total_questions=8
#     ):

#         self.candidate_name = candidate_name
#         self.target_role = target_role
#         self.experience = experience
#         self.skills = skills
#         self.interview_type = interview_type
#         self.difficulty = difficulty
#         self.total_questions = total_questions

#         self.history = []
#         self.current_question = None
#         self.current_analysis = None
#         self.question_number = 0

#         self.session_recorder = SessionRecorder(
#         candidate_name=candidate_name,
#         target_role=target_role,
#         experience=experience,
#         skills=skills,
#         interview_type=interview_type,
#         difficulty=difficulty,
#         total_questions=total_questions
#         )

#         self.question_started_at = None
#     # -----------------------------------------
#     # START INTERVIEW
#     # -----------------------------------------

#     def start_interview(self):

#         self.question_number = 1

#         self.current_question = generate_question(
#             candidate_name=self.candidate_name,
#             target_role=self.target_role,
#             experience=self.experience,
#             skills=self.skills,
#             interview_type=self.interview_type,
#             difficulty=self.difficulty,
#             history=self.history
#         )

#         self.session_recorder.add_question(
#         question_number=self.question_number,
#         question=self.current_question,
#         difficulty=self.difficulty
#     )

#         self.question_started_at = time.time()

#         return self.current_question

#     # -----------------------------------------
#     # SUBMIT ANSWER
#     # -----------------------------------------

#     def submit_answer(self, answer):

#         if not self.current_question:
#             raise ValueError(
#                 "Interview has not been started."
#             )

#         # -----------------------------------------
#         # ANALYZE ANSWER
#         # -----------------------------------------

#         analysis = analyze_answer(
#             question=self.current_question,
#             answer=answer,
#             target_role=self.target_role,
#             skills=self.skills
#         )
#         response_time = None
#         if self.question_started_at is not None:
#             response_time = round(
#                 time.time() - self.question_started_at,
#                 2
#             )
#         self.session_recorder.add_answer(
#             question_number=self.question_number,
#             answer=answer,
#             analysis=analysis,
#             response_time_seconds=response_time
#         )
#         self.current_analysis = analysis

#         # -----------------------------------------
#         # SAVE QUESTION + ANSWER + ANALYSIS
#         # -----------------------------------------

#         self.history.append({
#             "question_number": self.question_number,
#             "question": self.current_question,
#             "answer": answer,
#             "analysis": analysis
#         })

#         # -----------------------------------------
#         # CHECK INTERVIEW END
#         # -----------------------------------------

#         if self.question_number >= self.total_questions:

#             self.current_question = None

#             return None

#         # -----------------------------------------
#         # ADAPT DIFFICULTY
#         # -----------------------------------------

#         self.update_difficulty(analysis)

#         # -----------------------------------------
#         # GENERATE NEXT QUESTION
#         # -----------------------------------------

#         self.question_number += 1

#         self.current_question = generate_question(
#             candidate_name=self.candidate_name,
#             target_role=self.target_role,
#             experience=self.experience,
#             skills=self.skills,
#             interview_type=self.interview_type,
#             difficulty=self.difficulty,
#             history=self.history
#         )

#         return self.current_question

#     # -----------------------------------------
#     # ADAPTIVE DIFFICULTY
#     # -----------------------------------------

#     def update_difficulty(self, analysis):

#         score = analysis.get("overall", 50)

#         if score >= 85:

#             if self.difficulty == "Beginner":
#                 self.difficulty = "Intermediate"

#             elif self.difficulty == "Intermediate":
#                 self.difficulty = "Advanced"

#         elif score < 55:

#             if self.difficulty == "Advanced":
#                 self.difficulty = "Intermediate"

#             elif self.difficulty == "Intermediate":
#                 self.difficulty = "Beginner"

#     # -----------------------------------------
#     # CHECK INTERVIEW STATUS
#     # -----------------------------------------

#     def is_finished(self):

#         return self.current_question is None

#     # -----------------------------------------
#     # GET HISTORY
#     # -----------------------------------------

#     def get_history(self):

#         return self.history

#     # -----------------------------------------
#     # GET CURRENT ANALYSIS
#     # -----------------------------------------

#     def get_current_analysis(self):

#         return self.current_analysis 

################### SESSSION 2 ########################


# from modules.interviewer import generate_question
# from modules.answer_analyzer import analyze_answer
# from modules.session_recorder import SessionRecorder
# from modules.visual_analyzer import VisualAnalyzer
# import time


# class InterviewEngine:

#     def __init__(
#         self,
#         candidate_name,
#         target_role,
#         experience,
#         skills,
#         interview_type,
#         difficulty,
#         total_questions=8
#     ):

#         # ==================================================
#         # CANDIDATE INFORMATION
#         # ==================================================

#         self.candidate_name = candidate_name
#         self.target_role = target_role
#         self.experience = experience
#         self.skills = skills

#         # ==================================================
#         # INTERVIEW SETTINGS
#         # ==================================================

#         self.interview_type = interview_type
#         self.difficulty = difficulty
#         self.total_questions = total_questions

#         # ==================================================
#         # INTERVIEW STATE
#         # ==================================================

#         self.history = []

#         self.current_question = None

#         self.current_analysis = None

#         self.question_number = 0

#         # ==================================================
#         # RESPONSE TIMER
#         # ==================================================

#         self.question_started_at = None

#         # ==================================================
#         # SESSION RECORDER
#         # ==================================================

#         self.session_recorder = SessionRecorder(

#             candidate_name=candidate_name,

#             target_role=target_role,

#             experience=experience,

#             skills=skills,

#             interview_type=interview_type,

#             difficulty=difficulty,

#             total_questions=total_questions
#         )

#         self.visual_analyzer = VisualAnalyzer()
#         self.visual_analysis_active = False


#     # ======================================================
#     # START INTERVIEW
#     # ======================================================

#     def start_interview(self):

#         # First question
#         self.question_number = 1

#         # Generate question
#         self.current_question = generate_question(

#             candidate_name=self.candidate_name,

#             target_role=self.target_role,

#             experience=self.experience,

#             skills=self.skills,

#             interview_type=self.interview_type,

#             difficulty=self.difficulty,

#             history=self.history
#         )

#         # Record question
#         self.session_recorder.add_question(

#             question_number=self.question_number,

#             question=self.current_question,

#             difficulty=self.difficulty
#         )

#         # Start response timer
#         self.question_started_at = time.time()

#         return self.current_question


#     # ======================================================
#     # SUBMIT ANSWER
#     # ======================================================

#     def submit_answer(self, answer):

#         # --------------------------------------------------
#         # Validate interview state
#         # --------------------------------------------------

#         if not self.current_question:

#             raise ValueError(
#                 "Interview has not been started."
#             )

#         if not answer or not answer.strip():

#             raise ValueError(
#                 "Answer cannot be empty."
#             )

#         # --------------------------------------------------
#         # Calculate response time
#         # --------------------------------------------------

#         response_time = None

#         if self.question_started_at is not None:

#             response_time = round(
#                 time.time()
#                 - self.question_started_at,
#                 2
#             )

#         # --------------------------------------------------
#         # Analyze answer
#         # --------------------------------------------------

#         analysis = analyze_answer(

#             question=self.current_question,

#             answer=answer,

#             target_role=self.target_role,

#             skills=self.skills
#         )

#         self.current_analysis = analysis

#         # --------------------------------------------------
#         # Save answer to session recorder
#         # --------------------------------------------------

#         self.session_recorder.add_answer(

#             question_number=self.question_number,

#             answer=answer,

#             analysis=analysis,

#             response_time_seconds=response_time
#         )

#         visual_metrics = {}
#         if self.visual_analysis_active:
#             visual_metrics = (
#                 self.visual_analyzer.get_metrics()
#                 )
#             self.session_recorder.add_visual_metrics(
#                     question_number=self.question_number,
#                     metrics=visual_metrics
#                 )

#         # --------------------------------------------------
#         # Save answer to interview history
#         # --------------------------------------------------

#         self.history.append({

#             "question_number":
#                 self.question_number,

#             "question":
#                 self.current_question,

#             "answer":
#                 answer,

#             "analysis":
#                 analysis,

#             "response_time_seconds":
#                 response_time
#         })

#         # ==================================================
#         # CHECK WHETHER INTERVIEW IS COMPLETE
#         # ==================================================

#         if self.question_number >= self.total_questions:
#             self.current_question = None
#             self.question_started_at = None
#     # ------------------------------------------
#     # Final visual metrics
#     # ------------------------------------------
#             if self.visual_analysis_active:

#                 final_visual_metrics = (
#                     self.visual_analyzer.get_metrics()
#                 )

#                 self.session_recorder.set_session_metrics({

#                     "visual": final_visual_metrics

#                 })

#                 self.visual_analysis_active = False

#             # ------------------------------------------
#             # End session
#             # ------------------------------------------

#             self.session_recorder.end_session()

#             # ------------------------------------------
#             # Save session
#             # ------------------------------------------

#             filepath = (
#                 self.session_recorder.save()
#             )

#             self.session_filepath = filepath

#             return None
    
#         # ==================================================
#         # ADAPT DIFFICULTY
#         # ==================================================

#         self.update_difficulty(analysis)

#         # ==================================================
#         # MOVE TO NEXT QUESTION
#         # ==================================================

#         self.question_number += 1

#         # Generate next question
#         self.current_question = generate_question(

#             candidate_name=self.candidate_name,

#             target_role=self.target_role,

#             experience=self.experience,

#             skills=self.skills,

#             interview_type=self.interview_type,

#             difficulty=self.difficulty,

#             history=self.history
#         )

#         # --------------------------------------------------
#         # Record next question
#         # --------------------------------------------------

#         self.session_recorder.add_question(

#             question_number=self.question_number,

#             question=self.current_question,

#             difficulty=self.difficulty
#         )

#         # --------------------------------------------------
#         # Restart response timer
#         # --------------------------------------------------

#         self.question_started_at = time.time()

#         return self.current_question


#     # ======================================================
#     # ADAPTIVE DIFFICULTY
#     # ======================================================

#     def update_difficulty(self, analysis):

#         score = analysis.get(
#             "overall",
#             50
#         )

#         # --------------------------------------------------
#         # Strong performance
#         # --------------------------------------------------

#         if score >= 85:

#             if self.difficulty == "Beginner":

#                 self.difficulty = "Intermediate"

#             elif self.difficulty == "Intermediate":

#                 self.difficulty = "Advanced"

#         # --------------------------------------------------
#         # Weak performance
#         # --------------------------------------------------

#         elif score < 55:

#             if self.difficulty == "Advanced":

#                 self.difficulty = "Intermediate"

#             elif self.difficulty == "Intermediate":

#                 self.difficulty = "Beginner"


#     # ======================================================
#     # CHECK INTERVIEW STATUS
#     # ======================================================

#     def is_finished(self):

#         return self.current_question is None


#     # ======================================================
#     # GET HISTORY
#     # ======================================================

#     def get_history(self):

#         return self.history


#     # ======================================================
#     # GET CURRENT ANALYSIS
#     # ======================================================

#     def get_current_analysis(self):

#         return self.current_analysis


#     # ======================================================
#     # GET SESSION
#     # ======================================================

#     def get_session(self):

#         return self.session_recorder.get_session()


#     # ======================================================
#     # GET SESSION FILE
#     # ======================================================

#     def get_session_filepath(self):

#         return getattr(
#             self,
#             "session_filepath",
#             None
#         )
# # ======================================================
# # # START VISUAL ANALYSIS
# # ======================================================

#     def start_visual_analysis(self):

#         self.visual_analyzer.start()

#         self.visual_analysis_active = True


#     # ======================================================
#     # PROCESS WEBCAM FRAME
#     # ======================================================

#     def process_visual_frame(self, frame):

#         if not self.visual_analysis_active:

#             self.start_visual_analysis()

#         return self.visual_analyzer.process_frame(
#             frame
#         )


#     # ======================================================
#     # GET CURRENT VISUAL METRICS
#     # ======================================================

#     def get_visual_metrics(self):

#         return self.visual_analyzer.get_metrics()


#     # ======================================================
#     # STOP VISUAL ANALYSIS
#     # ======================================================

#     def stop_visual_analysis(self):

#         if not self.visual_analysis_active:

#             return {}

#         metrics = (
#             self.visual_analyzer.get_metrics()
#         )

#         self.visual_analysis_active = False

#         return metrics


#     # ======================================================
#     # RELEASE VISUAL RESOURCES
#     # ======================================================

#     def release_visual_analyzer(self):

#         self.visual_analyzer.release()

#         self.visual_analysis_active = False
#===========================================================



# import cv2
# import threading
# from modules.visual_analyzer import VisualAnalyzer
# from modules.interviewer import generate_question
# from modules.answer_analyzer import analyze_answer
# from modules.session_recorder import SessionRecorder
# import time
# import json
# import os
# from datetime import datetime

# class InterviewEngine:

#     def __init__(
#         self,
#         candidate_name,
#         target_role,
#         experience,
#         skills,
#         interview_type,
#         difficulty,
#         total_questions=8,
#         resume_profile=None
#     ):

#         self.candidate_name = candidate_name
#         self.target_role = target_role
#         self.experience = experience
#         self.skills = skills
#         self.interview_type = interview_type
#         self.difficulty = difficulty
#         self.total_questions = total_questions

#         # NEW:
#         # Complete parsed resume information
#         self.resume_profile = (
#             resume_profile
#             if resume_profile
#             else {}
#         )

#         self.history = []

#         self.current_question = None
#         self.current_analysis = None

#         self.question_number = 0

#         self.question_started_at = None
#         self.visual_analyzer = None
#         self.visual_metrics = None
#         self.visual_analysis_active = False
#         self.camera = None
#         self.visual_thread = None
#         self.visual_stop_event = threading.Event()
#         self.visual_running = False
#         self.visual_error = None

#         self.session_recorder = SessionRecorder(
#             candidate_name=candidate_name,
#             target_role=target_role,
#             experience=experience,
#             skills=skills,
#             interview_type=interview_type,
#             difficulty=difficulty,
#             total_questions=total_questions
#         )


#     # =========================================================
#     # START INTERVIEW
#     # =========================================================

#     def start_interview(self):

#         self.question_number = 1

#         self.current_question = generate_question(

#             candidate_name=self.candidate_name,

#             target_role=self.target_role,

#             experience=self.experience,

#             skills=self.skills,

#             interview_type=self.interview_type,

#             difficulty=self.difficulty,

#             history=self.history,

#             # NEW
#             resume_profile=self.resume_profile
#         )

#         self.session_recorder.add_question(

#             question_number=self.question_number,

#             question=self.current_question,

#             difficulty=self.difficulty
#         )

#         self.question_started_at = time.time()

#         return self.current_question


#     # =========================================================
#     # SUBMIT ANSWER
#     # =========================================================

#     def submit_answer(self, answer):

#         if not self.current_question:

#             raise ValueError(
#                 "Interview has not been started."
#             )


#         # =====================================================
#         # ANALYZE ANSWER
#         # =====================================================

#         analysis = analyze_answer(

#             question=self.current_question,

#             answer=answer,

#             target_role=self.target_role,

#             skills=self.skills
#         )


#         # =====================================================
#         # RESPONSE TIME
#         # =====================================================

#         response_time = None

#         if self.question_started_at is not None:

#             response_time = round(

#                 time.time()
#                 - self.question_started_at,

#                 2
#             )


#         # =====================================================
#         # RECORD ANSWER
#         # =====================================================

#         self.session_recorder.add_answer(

#             question_number=self.question_number,

#             answer=answer,

#             analysis=analysis,

#             response_time_seconds=response_time
#         )


#         self.current_analysis = analysis


#         # =====================================================
#         # SAVE HISTORY
#         # =====================================================

#         self.history.append({

#             "question_number":
#                 self.question_number,

#             "question":
#                 self.current_question,

#             "answer":
#                 answer,

#             "analysis":
#                 analysis,

#             "response_time_seconds":
#                 response_time
#         })


#         # =====================================================
#         # CHECK INTERVIEW END
#         # =====================================================

#         # if (
#         #     self.question_number
#         #     >= self.total_questions
#         # ):

#         #     self.current_question = None

#         #     return None
#         if (
#             self.question_number
#             >= self.total_questions
#         ):

#             self.current_question = None

#             # Stop continuous visual analysis
#             self.stop_visual_analysis()

#             return None

#         # =====================================================
#         # ADAPT DIFFICULTY
#         # =====================================================

#         self.update_difficulty(
#             analysis
#         )


#         # =====================================================
#         # NEXT QUESTION
#         # =====================================================

#         self.question_number += 1

#         self.current_question = generate_question(

#             candidate_name=self.candidate_name,

#             target_role=self.target_role,

#             experience=self.experience,

#             skills=self.skills,

#             interview_type=self.interview_type,

#             difficulty=self.difficulty,

#             history=self.history,

#             # NEW
#             resume_profile=self.resume_profile
#         )

#         self.question_started_at = time.time()

#         return self.current_question


#     # =========================================================
#     # ADAPTIVE DIFFICULTY
#     # =========================================================

#     def update_difficulty(self, analysis):

#         score = analysis.get(
#             "overall",
#             50
#         )


#         if score >= 85:

#             if self.difficulty == "Beginner":

#                 self.difficulty = "Intermediate"

#             elif self.difficulty == "Intermediate":

#                 self.difficulty = "Advanced"


#         elif score < 55:

#             if self.difficulty == "Advanced":

#                 self.difficulty = "Intermediate"

#             elif self.difficulty == "Intermediate":

#                 self.difficulty = "Beginner"


#     # =========================================================
#     # STATUS
#     # =========================================================

#     def is_finished(self):

#         return (
#             self.current_question
#             is None
#         )


#     # =========================================================
#     # HISTORY
#     # =========================================================

#     def get_history(self):

#         return self.history


#     # =========================================================
#     # CURRENT ANALYSIS
#     # =========================================================

#     def get_current_analysis(self):

#         return self.current_analysis


#     # =========================================================
#     # RESUME PROFILE
#     # =========================================================

#     def get_resume_profile(self):

#         return self.resume_profile

    
#     # # =========================================================
#     # # START VISUAL ANALYSIS
#     # # =========================================================

#     # def start_visual_analysis(self):

#     #     if self.visual_analyzer is None:

#     #         self.visual_analyzer = VisualAnalyzer()

#     #     self.visual_analyzer.start()

#     #     print(
#     #         "Visual analysis started."
#     #     )


#     # # =========================================================
#     # # PROCESS VISUAL FRAME
#     # # =========================================================

#     # def process_visual_frame(self, frame):

#     #     if self.visual_analyzer is None:

#     #         raise RuntimeError(
#     #             "Visual analysis has not been started."
#     #         )

#     #     return self.visual_analyzer.process_frame(
#     #         frame
#     #     )


#     # # =========================================================
#     # # STOP VISUAL ANALYSIS
#     # # =========================================================

#     # def stop_visual_analysis(self):

#     #     if self.visual_analyzer is None:

#     #         return None

#     #     self.visual_metrics = (
#     #         self.visual_analyzer.get_metrics()
#     #     )

#     #     self.visual_analyzer.release()

#     #     return self.visual_metrics


#     # # =========================================================
#     # # GET VISUAL METRICS
#     # # =========================================================

#     # def get_visual_metrics(self):

#     #     return self.visual_metrics 
#         # =========================================================
#     # START CONTINUOUS VISUAL ANALYSIS
#     # =========================================================

#     def start_visual_analysis(self):

#         if self.visual_analyzer is None:
#             self.visual_analyzer = VisualAnalyzer()

#         if not self.visual_analysis_active:

#             self.visual_analyzer.start()

#             self.visual_analysis_active = True

#             print(
#                 "Continuous visual analysis started."
#             )
#     # =========================================================
#     # BACKGROUND VISUAL ANALYSIS LOOP
#     # =========================================================

#     def _visual_analysis_loop(self):

#         try:

#             while not self.visual_stop_event.is_set():

#                 if self.camera is None:
#                     break

#                 success, frame = self.camera.read()

#                 if not success:

#                     self.visual_error = (
#                         "Could not read webcam frame."
#                     )

#                     break

#                 try:

#                     self.visual_analyzer.process_frame(
#                         frame
#                     )

#                 except Exception as error:

#                     self.visual_error = str(error)

#                     break

#         except Exception as error:

#             self.visual_error = str(error)

#         finally:

#             self.visual_running = False


#     # =========================================================
#     # PROCESS VISUAL FRAME
#     # =========================================================

#     def process_visual_frame(self, frame):

#         if self.visual_analyzer is None:

#             raise RuntimeError(
#                 "Visual analysis has not been started."
#             )

#         return self.visual_analyzer.process_frame(
#             frame
#         )


#     # =========================================================
#     # STOP VISUAL ANALYSIS
#     # =========================================================

#     def stop_visual_analysis(self):

#         # Already stopped
#         if (
#             self.visual_analyzer is None
#             and self.camera is None
#         ):
#             return self.visual_metrics

#         print(
#             "Stopping continuous visual analysis..."
#         )

#         # Tell background thread to stop
#         self.visual_stop_event.set()

#         # Wait for thread
#         if self.visual_thread is not None:

#             if self.visual_thread.is_alive():

#                 self.visual_thread.join(
#                     timeout=3
#                 )

#         # Close webcam
#         if self.camera is not None:

#             self.camera.release()

#             self.camera = None

#         # Get final metrics BEFORE releasing analyzer
#         if self.visual_analyzer is not None:

#             self.visual_metrics = (
#                 self.visual_analyzer.get_metrics()
#             )

#             self.visual_analyzer.release()

#         self.visual_thread = None

#         self.visual_running = False

#         print(
#             "Continuous visual analysis stopped."
#         )

#         return self.visual_metrics


#     # =========================================================
#     # GET VISUAL METRICS
#     # =========================================================

#     def get_visual_metrics(self):

#         # If analysis is currently running,
#         # obtain the latest available metrics.

#         if self.visual_analyzer is not None:

#             try:

#                 self.visual_metrics = (
#                     self.visual_analyzer.get_metrics()
#                 )

#             except Exception:

#                 pass

#         return self.visual_metrics


#     # =========================================================
#     # VISUAL ANALYSIS STATUS
#     # =========================================================

#     def is_visual_analysis_running(self):

#         return self.visual_running


#     # =========================================================
#     # VISUAL ANALYSIS ERROR
#     # =========================================================

#     def get_visual_error(self):

#         return self.visual_error


#     # =========================================================
#     # FINAL INTERVIEW REPORT
#     # =========================================================

#     def generate_final_report(self):

#         if not self.history:
#             return {
#                 "status": "No interview data available."
#             }

#         # -----------------------------------------------------
#         # COLLECT ANSWER SCORES
#         # -----------------------------------------------------

#         scores = []

#         for item in self.history:

#             analysis = item.get(
#                 "analysis",
#                 {}
#             )

#             scores.append({
#                 "question_number":
#                     item.get("question_number"),

#                 "overall":
#                     analysis.get("overall", 0),

#                 "technical_correctness":
#                     analysis.get(
#                         "technical_correctness",
#                         0
#                     ),

#                 "relevance":
#                     analysis.get(
#                         "relevance",
#                         0
#                     ),

#                 "depth":
#                     analysis.get(
#                         "depth",
#                         0
#                     ),

#                 "logical_reasoning":
#                     analysis.get(
#                         "logical_reasoning",
#                         0
#                     ),

#                 "completeness":
#                     analysis.get(
#                         "completeness",
#                         0
#                     ),

#                 "communication":
#                     analysis.get(
#                         "communication",
#                         0
#                     )
#             })


#         # -----------------------------------------------------
#         # OVERALL SCORE
#         # -----------------------------------------------------

#         overall_scores = [
#             item["overall"]
#             for item in scores
#         ]

#         average_score = round(
#             sum(overall_scores)
#             / len(overall_scores),
#             2
#         )


#         # -----------------------------------------------------
#         # STRONGEST / WEAKEST AREAS
#         # -----------------------------------------------------

#         categories = [
#             "technical_correctness",
#             "relevance",
#             "depth",
#             "logical_reasoning",
#             "completeness",
#             "communication"
#         ]

#         category_averages = {}

#         for category in categories:

#             values = [
#                 item[category]
#                 for item in scores
#             ]

#             category_averages[category] = round(
#                 sum(values) / len(values),
#                 2
#             )


#         strongest_area = max(
#             category_averages,
#             key=category_averages.get
#         )

#         weakest_area = min(
#             category_averages,
#             key=category_averages.get
#         )


#         # -----------------------------------------------------
#         # RECOMMENDATION
#         # -----------------------------------------------------

#         if average_score >= 85:

#             recommendation = (
#                 "Strong performance. "
#                 "Candidate demonstrates good technical "
#                 "understanding and interview readiness."
#             )

#         elif average_score >= 70:

#             recommendation = (
#                 "Good performance. "
#                 "Candidate shows solid potential but "
#                 "should strengthen some technical areas."
#             )

#         elif average_score >= 55:

#             recommendation = (
#                 "Moderate performance. "
#                 "Additional preparation is recommended "
#                 "before a technical interview."
#             )

#         else:

#             recommendation = (
#                 "Needs improvement. "
#                 "Candidate should strengthen fundamental "
#                 "technical concepts and communication."
#             )


#         # -----------------------------------------------------
#         # RESPONSE TIMES
#         # -----------------------------------------------------

#         response_times = []

#         for item in self.history:

#             answer_data = item.get(
#                 "analysis",
#                 {}
#             )

#             # Response time is stored by SessionRecorder,
#             # so this remains optional here.
#             response_time = item.get(
#                 "response_time_seconds"
#             )

#             if response_time is not None:

#                 response_times.append(
#                     response_time
#                 )


#         average_response_time = None

#         if response_times:

#             average_response_time = round(
#                 sum(response_times)
#                 / len(response_times),
#                 2
#             )


#         # -----------------------------------------------------
#         # FINAL REPORT
#         # -----------------------------------------------------

#         report = {

#             "candidate_name":
#                 self.candidate_name,

#             "target_role":
#                 self.target_role,

#             "experience":
#                 self.experience,

#             "interview_type":
#                 self.interview_type,

#             "questions_answered":
#                 len(self.history),

#             "average_score":
#                 average_score,

#             "category_scores":
#                 category_averages,

#             "strongest_area":
#                 strongest_area,

#             "weakest_area":
#                 weakest_area,

#             "average_response_time_seconds":
#                 average_response_time,

#             "visual_metrics":
#                 self.visual_metrics,

#             "recommendation":
#                 recommendation,

#             "question_scores":
#                 scores
#         }


#         return report  
#     # =========================================================
#     # SAVE FINAL INTERVIEW REPORT
#     # =========================================================

#     def save_final_report(self, output_directory="reports"):

#         # -----------------------------------------------------
#         # GENERATE REPORT
#         # -----------------------------------------------------

#         report = self.generate_final_report()


#         # -----------------------------------------------------
#         # CREATE REPORT DIRECTORY
#         # -----------------------------------------------------

#         os.makedirs(
#             output_directory,
#             exist_ok=True
#         )


#         # -----------------------------------------------------
#         # CREATE SAFE FILE NAME
#         # -----------------------------------------------------

#         safe_name = "".join(

#             character
#             if character.isalnum()
#             else "_"

#             for character in self.candidate_name
#         )


#         timestamp = datetime.now().strftime(
#             "%Y%m%d_%H%M%S"
#         )


#         filename = (
#             f"{safe_name}_"
#             f"{timestamp}.json"
#         )


#         filepath = os.path.join(
#             output_directory,
#             filename
#         )


#         # -----------------------------------------------------
#         # SAVE JSON
#         # -----------------------------------------------------

#         with open(
#             filepath,
#             "w",
#             encoding="utf-8"
#         ) as file:

#             json.dump(
#                 report,
#                 file,
#                 indent=4,
#                 ensure_ascii=False
#             )


#         print(
#             f"\nFinal report saved to:"
#             f"\n{filepath}"
#         )


#         return filepath

import json
import os
import time
from datetime import datetime

from modules.interviewer import generate_question
from modules.answer_analyzer import analyze_answer
from modules.session_recorder import SessionRecorder


class InterviewEngine:
    """
    Controls one complete interview session.

    Responsibilities:
    - Generate questions
    - Analyze answers
    - Track adaptive difficulty
    - Track response time
    - Store voice/transcript information
    - Store visual metrics
    - Preserve resume information
    - Generate the final report
    - Save detailed JSON session/report data
    """

    def __init__(
        self,
        candidate_name,
        target_role,
        experience,
        skills,
        interview_type,
        difficulty,
        total_questions=8,
        resume_profile=None
    ):

        self.candidate_name = candidate_name
        self.target_role = target_role
        self.experience = experience
        self.skills = skills
        self.interview_type = interview_type
        self.difficulty = difficulty
        self.starting_difficulty = difficulty
        self.total_questions = total_questions

        self.resume_profile = (
            resume_profile
            if resume_profile
            else {}
        )

        self.history = []

        self.current_question = None
        self.current_analysis = None

        self.question_number = 0
        self.question_started_at = None

        self.started_at = datetime.now().isoformat()
        self.ended_at = None

        # =====================================================
        # VISUAL ANALYSIS
        # =====================================================

        self.visual_analyzer = None
        self.visual_metrics = None
        self.visual_analysis_active = False

        self.current_question_visual_metrics = None

        # =====================================================
        # SESSION RECORDER
        # =====================================================

        self.session_recorder = SessionRecorder(
            candidate_name=candidate_name,
            target_role=target_role,
            experience=experience,
            skills=skills,
            interview_type=interview_type,
            difficulty=difficulty,
            total_questions=total_questions
        )

    # =========================================================
    # START INTERVIEW
    # =========================================================

    def start_interview(self):

        self.question_number = 1

        self.started_at = datetime.now().isoformat()

        self.current_question = generate_question(
            candidate_name=self.candidate_name,
            target_role=self.target_role,
            experience=self.experience,
            skills=self.skills,
            interview_type=self.interview_type,
            difficulty=self.difficulty,
            history=self.history,
            resume_profile=self.resume_profile
        )

        self.session_recorder.add_question(
            question_number=self.question_number,
            question=self.current_question,
            difficulty=self.difficulty
        )

        self.question_started_at = time.time()

        return self.current_question

    # =========================================================
    # VISUAL ANALYZER
    # =========================================================

    def set_visual_analyzer(self, analyzer):

        self.visual_analyzer = analyzer

        self.visual_analysis_active = (
            analyzer is not None
        )

        self.visual_metrics = None

    def start_visual_analysis(self):

        if self.visual_analyzer is None:
            return None

        try:
            self.visual_analyzer.start()
        except Exception as error:
            print(
                f"Visual analyzer start error: {error}"
            )
            return False

        self.visual_analysis_active = True

        return True

    def record_visual_metrics(self, metrics):

        if not metrics:
            return

        self.current_question_visual_metrics = metrics
        self.visual_metrics = metrics

        self.session_recorder.add_visual_metrics(
            question_number=self.question_number,
            metrics=metrics
        )

    def get_visual_metrics(self):

        if self.visual_analyzer is not None:

            try:

                metrics = (
                    self.visual_analyzer.get_metrics()
                )

                if metrics:
                    self.visual_metrics = metrics

            except Exception as error:

                print(
                    f"Could not read visual metrics: {error}"
                )

        return self.visual_metrics

    def stop_visual_analysis(self):

        if self.visual_analyzer is None:

            self.visual_analysis_active = False

            return self.visual_metrics

        try:

            metrics = (
                self.visual_analyzer.get_metrics()
            )

            if metrics:
                self.visual_metrics = metrics

        except Exception:
            pass

        try:

            self.visual_analyzer.release()

        except Exception as error:

            print(
                f"Visual analyzer release error: {error}"
            )

        self.visual_analysis_active = False

        return self.visual_metrics

    def is_visual_analysis_running(self):

        return self.visual_analysis_active

    def get_visual_error(self):

        if self.visual_analyzer is None:
            return None

        return getattr(
            self.visual_analyzer,
            "visual_error",
            None
        )

    # =========================================================
    # SUBMIT ANSWER
    # =========================================================

    def submit_answer(
        self,
        answer,
        answer_source="typed",
        voice_metrics=None
    ):
        """
        Submit one candidate answer.

        answer_source:
            "typed"
            "speech_to_text"

        voice_metrics:
            Optional dictionary. The current speech.py does not
            generate these metrics, so this remains optional.
        """

        if not self.current_question:

            raise ValueError(
                "Interview has not been started."
            )

        answer = (
            answer.strip()
            if isinstance(answer, str)
            else str(answer)
        )

        # =====================================================
        # ANALYZE ANSWER
        # =====================================================

        analysis = analyze_answer(
            question=self.current_question,
            answer=answer,
            target_role=self.target_role,
            skills=self.skills
        )

        if not isinstance(analysis, dict):
            analysis = {
                "overall": 0,
                "summary": str(analysis),
                "strengths": [],
                "improvements": []
            }

        # =====================================================
        # RESPONSE TIME
        # =====================================================

        response_time = None

        if self.question_started_at is not None:

            response_time = round(
                time.time()
                - self.question_started_at,
                2
            )

        # =====================================================
        # VISUAL METRICS
        # =====================================================

        visual_metrics = (
            self.current_question_visual_metrics
        )

        if (
            not visual_metrics
            and self.visual_analyzer is not None
        ):

            try:

                visual_metrics = (
                    self.visual_analyzer.get_metrics()
                )

            except Exception:

                visual_metrics = None

        # =====================================================
        # RECORD ANSWER
        # =====================================================

        self.session_recorder.add_answer(
            question_number=self.question_number,
            answer=answer,
            analysis=analysis,
            response_time_seconds=response_time
        )

        # =====================================================
        # VOICE METRICS
        # =====================================================

        if voice_metrics is not None:

            self.session_recorder.add_voice_metrics(
                question_number=self.question_number,
                metrics=voice_metrics
            )

        # =====================================================
        # VISUAL METRICS
        # =====================================================

        if visual_metrics:

            self.session_recorder.add_visual_metrics(
                question_number=self.question_number,
                metrics=visual_metrics
            )

        # =====================================================
        # CURRENT ANALYSIS
        # =====================================================

        self.current_analysis = analysis

        # =====================================================
        # HISTORY
        # =====================================================

        self.history.append({

            "question_number":
                self.question_number,

            "question":
                self.current_question,

            "answer":
                answer,

            "answer_source":
                answer_source,

            "analysis":
                analysis,

            "response_time_seconds":
                response_time,

            "voice_metrics":
                voice_metrics
                if voice_metrics
                else {},

            "visual_metrics":
                visual_metrics
                if visual_metrics
                else {}
        })

        # =====================================================
        # INTERVIEW END
        # =====================================================

        if (
            self.question_number
            >= self.total_questions
        ):

            self.current_question = None

            self.ended_at = datetime.now().isoformat()

            self.stop_visual_analysis()

            self.session_recorder.end_session()

            return None

        # =====================================================
        # ADAPT DIFFICULTY
        # =====================================================

        self.update_difficulty(
            analysis
        )

        # =====================================================
        # NEXT QUESTION
        # =====================================================

        self.question_number += 1

        self.current_question = generate_question(
            candidate_name=self.candidate_name,
            target_role=self.target_role,
            experience=self.experience,
            skills=self.skills,
            interview_type=self.interview_type,
            difficulty=self.difficulty,
            history=self.history,
            resume_profile=self.resume_profile
        )

        self.session_recorder.add_question(
            question_number=self.question_number,
            question=self.current_question,
            difficulty=self.difficulty
        )

        self.question_started_at = time.time()

        self.current_question_visual_metrics = None

        return self.current_question

    # =========================================================
    # ADAPTIVE DIFFICULTY
    # =========================================================

    def update_difficulty(self, analysis):

        try:

            score = float(
                analysis.get(
                    "overall",
                    50
                )
            )

        except (
            TypeError,
            ValueError
        ):

            score = 50

        if score >= 85:

            if self.difficulty == "Beginner":

                self.difficulty = "Intermediate"

            elif self.difficulty == "Intermediate":

                self.difficulty = "Advanced"

        elif score < 55:

            if self.difficulty == "Advanced":

                self.difficulty = "Intermediate"

            elif self.difficulty == "Intermediate":

                self.difficulty = "Beginner"

    # =========================================================
    # STATUS
    # =========================================================

    def is_finished(self):

        return (
            self.current_question is None
            and len(self.history) > 0
        )

    # =========================================================
    # HISTORY
    # =========================================================

    def get_history(self):

        return self.history

    # =========================================================
    # CURRENT ANALYSIS
    # =========================================================

    def get_current_analysis(self):

        return self.current_analysis

    # =========================================================
    # RESUME
    # =========================================================

    def get_resume_profile(self):

        return self.resume_profile

    # =========================================================
    # SESSION DURATION
    # =========================================================

    def get_session_duration_seconds(self):

        try:

            start = datetime.fromisoformat(
                self.started_at
            )

            end_string = (
                self.ended_at
                if self.ended_at
                else datetime.now().isoformat()
            )

            end = datetime.fromisoformat(
                end_string
            )

            return round(
                (end - start).total_seconds(),
                2
            )

        except Exception:

            return None

    # =========================================================
    # SAFE NUMBER
    # =========================================================

    @staticmethod
    def _number(value, default=0):

        try:
            return float(value)
        except (
            TypeError,
            ValueError
        ):
            return default

    # =========================================================
    # FINAL REPORT DATA
    # =========================================================

    def generate_final_report(self):

        if not self.history:

            return {
                "status":
                    "No interview data available."
            }

        categories = [

            "technical_correctness",
            "relevance",
            "depth",
            "logical_reasoning",
            "completeness",
            "communication"
        ]

        category_values = {
            category: []
            for category in categories
        }

        overall_scores = []

        response_times = []

        question_history = []

        all_strengths = []
        all_improvements = []

        for item in self.history:

            analysis = item.get(
                "analysis",
                {}
            )

            overall = self._number(
                analysis.get(
                    "overall",
                    0
                )
            )

            overall_scores.append(
                overall
            )

            for category in categories:

                category_values[
                    category
                ].append(
                    self._number(
                        analysis.get(
                            category,
                            0
                        )
                    )
                )

            response_time = item.get(
                "response_time_seconds"
            )

            if response_time is not None:

                try:

                    response_times.append(
                        float(response_time)
                    )

                except (
                    TypeError,
                    ValueError
                ):

                    pass

            strengths = analysis.get(
                "strengths",
                []
            )

            improvements = analysis.get(
                "improvements",
                []
            )

            if isinstance(
                strengths,
                list
            ):

                all_strengths.extend(
                    strengths
                )

            if isinstance(
                improvements,
                list
            ):

                all_improvements.extend(
                    improvements
                )

            question_history.append({

                "question_number":
                    item.get(
                        "question_number"
                    ),

                "question":
                    item.get(
                        "question",
                        ""
                    ),

                "answer":
                    item.get(
                        "answer",
                        ""
                    ),

                "answer_source":
                    item.get(
                        "answer_source",
                        "typed"
                    ),

                "response_time_seconds":
                    response_time,

                "analysis":
                    analysis,

                "voice_metrics":
                    item.get(
                        "voice_metrics",
                        {}
                    ),

                "visual_metrics":
                    item.get(
                        "visual_metrics",
                        {}
                    )
            })

        # =====================================================
        # OVERALL
        # =====================================================

        average_score = round(
            sum(overall_scores)
            / len(overall_scores),
            2
        ) if overall_scores else 0

        # =====================================================
        # CATEGORY AVERAGES
        # =====================================================

        category_averages = {}

        for category in categories:

            values = category_values[
                category
            ]

            category_averages[category] = (
                round(
                    sum(values)
                    / len(values),
                    2
                )
                if values
                else 0
            )

        strongest_area = (
            max(
                category_averages,
                key=category_averages.get
            )
            if category_averages
            else None
        )

        weakest_area = (
            min(
                category_averages,
                key=category_averages.get
            )
            if category_averages
            else None
        )

        # =====================================================
        # RESPONSE TIME
        # =====================================================

        average_response_time = None

        if response_times:

            average_response_time = round(
                sum(response_times)
                / len(response_times),
                2
            )

        # =====================================================
        # VISUAL SESSION METRICS
        # =====================================================

        final_visual_metrics = (
            self.get_visual_metrics()
        )

        visual_available = bool(
            final_visual_metrics
        )

        # =====================================================
        # VOICE SUMMARY
        # =====================================================

        speech_answers = [

            item
            for item in question_history

            if item.get(
                "answer_source"
            ) == "speech_to_text"
        ]

        typed_answers = [

            item
            for item in question_history

            if item.get(
                "answer_source"
            ) == "typed"
        ]

        voice_metrics_available = any(
            bool(
                item.get(
                    "voice_metrics"
                )
            )
            for item in question_history
        )

        # =====================================================
        # RECOMMENDATION
        # =====================================================

        if average_score >= 85:

            recommendation = (
                "Strong performance. "
                "The candidate demonstrated good "
                "technical understanding, relevance, "
                "reasoning, and interview readiness."
            )

        elif average_score >= 70:

            recommendation = (
                "Good performance. "
                "The candidate shows solid potential "
                "but should strengthen selected areas "
                "before a professional interview."
            )

        elif average_score >= 55:

            recommendation = (
                "Moderate performance. "
                "Additional preparation is recommended, "
                "particularly in the weaker evaluation areas."
            )

        else:

            recommendation = (
                "Needs improvement. "
                "The candidate should strengthen fundamental "
                "technical concepts and interview communication."
            )

        # =====================================================
        # DEDUPLICATE STRENGTHS / IMPROVEMENTS
        # =====================================================

        def unique_items(items):

            result = []
            seen = set()

            for item in items:

                text = str(item).strip()

                key = text.lower()

                if (
                    text
                    and key not in seen
                ):

                    seen.add(key)
                    result.append(text)

            return result

        all_strengths = unique_items(
            all_strengths
        )

        all_improvements = unique_items(
            all_improvements
        )

        # =====================================================
        # COMPLETE REPORT
        # =====================================================

        report = {

            "report_version":
                "1.0",

            "generated_at":
                datetime.now().isoformat(),

            "candidate": {

                "name":
                    self.candidate_name,

                "target_role":
                    self.target_role,

                "experience":
                    self.experience
            },

            "resume": {

                "file_name":
                    self.resume_profile.get(
                        "file_name",
                        ""
                    ),

                "summary":
                    self.resume_profile.get(
                        "summary",
                        ""
                    ),

                "skills":
                    self.resume_profile.get(
                        "skills",
                        []
                    ),

                "projects":
                    self.resume_profile.get(
                        "projects",
                        ""
                    ),

                "experience":
                    self.resume_profile.get(
                        "experience",
                        ""
                    ),

                "education":
                    self.resume_profile.get(
                        "education",
                        ""
                    ),

                "certifications":
                    self.resume_profile.get(
                        "certifications",
                        ""
                    ),

                "raw_text":
                    self.resume_profile.get(
                        "raw_text",
                        ""
                    )
            },

            "interview": {

                "type":
                    self.interview_type,

                "starting_difficulty":
                    self.starting_difficulty,

                "final_difficulty":
                    self.difficulty,

                "total_questions":
                    self.total_questions,

                "questions_answered":
                    len(self.history),

                "started_at":
                    self.started_at,

                "ended_at":
                    self.ended_at,

                "duration_seconds":
                    self.get_session_duration_seconds()
            },

            "overall_performance": {

                "average_score":
                    average_score,

                "category_scores":
                    category_averages,

                "strongest_area":
                    strongest_area,

                "weakest_area":
                    weakest_area
            },

            "response_timing": {

                "average_response_time_seconds":
                    average_response_time,

                "fastest_response_seconds":
                    min(response_times)
                    if response_times
                    else None,

                "slowest_response_seconds":
                    max(response_times)
                    if response_times
                    else None,

                "responses_measured":
                    len(response_times)
            },

            "voice_analysis": {

                "speech_to_text_answers":
                    len(speech_answers),

                "typed_answers":
                    len(typed_answers),

                "transcript_available":
                    len(speech_answers) > 0,

                "voice_metrics_available":
                    voice_metrics_available,

                "note":
                    (
                        "Voice answers are stored using "
                        "the speech-to-text transcript. "
                        "Additional acoustic voice metrics "
                        "are included only when actually "
                        "provided by the voice analyzer."
                    )
            },

            "visual_analysis": {

                "available":
                    visual_available,

                "metrics":
                    final_visual_metrics
                    if final_visual_metrics
                    else {},

                "note":
                    (
                        "These are webcam-derived "
                        "observable signals. They are not "
                        "definitive measurements of confidence, "
                        "personality, honesty, or competence."
                    )
            },

            "final_assessment": {

                "recommendation":
                    recommendation,

                "strengths":
                    all_strengths,

                "areas_for_improvement":
                    all_improvements
            },

            "question_history":
                question_history
        }

        return report

    # =========================================================
    # SAVE FINAL REPORT
    # =========================================================

    def save_final_report(
        self,
        output_directory="reports"
    ):

        report = (
            self.generate_final_report()
        )

        os.makedirs(
            output_directory,
            exist_ok=True
        )

        safe_name = "".join(

            character
            if character.isalnum()
            else "_"

            for character in self.candidate_name
        ).strip("_")

        if not safe_name:
            safe_name = "candidate"

        timestamp = datetime.now().strftime(
            "%Y%m%d_%H%M%S"
        )

        filename = (
            f"{safe_name}_"
            f"{timestamp}.json"
        )

        filepath = os.path.join(
            output_directory,
            filename
        )

        with open(
            filepath,
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                report,
                file,
                indent=4,
                ensure_ascii=False
            )

        # =====================================================
        # SAVE DETAILED SESSION
        # =====================================================

        try:

            self.session_recorder.end_session()

            self.session_recorder.save()

        except Exception as error:

            print(
                f"Could not save session data: {error}"
            )

        print(
            f"\nFinal report saved to:"
            f"\n{filepath}"
        )

        return filepath