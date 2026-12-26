
# import cv2
# import mediapipe as mp
# import numpy as np
# import time
# import os


# class VisualAnalyzer:
#     """
#     Webcam visual-signal analyzer using the
#     MediaPipe Tasks API.

#     Current measurements:
#         - Face detection
#         - Face position
#         - Approximate head direction
#         - Movement activity
#         - Basic framing/posture signal

#     These are observable visual signals and should
#     not be interpreted as definitive measurements
#     of confidence, personality, honesty, or ability.
#     """

#     def __init__(self):

#         # ==================================================
#         # MODEL PATH
#         # ==================================================

#         project_root = os.path.dirname(
#             os.path.dirname(
#                 os.path.abspath(__file__)
#             )
#         )

#         model_path = os.path.join(
#             project_root,
#             "models",
#             "blaze_face_short_range.tflite"
#         )

#         if not os.path.exists(model_path):

#             raise FileNotFoundError(
#                 "\nMediaPipe face model not found.\n\n"
#                 "Expected file:\n"
#                 f"{model_path}\n\n"
#                 "Create a 'models' folder and place:\n"
#                 "blaze_face_short_range.tflite\n"
#                 "inside it."
#             )

#         # ==================================================
#         # MEDIA PIPE TASKS
#         # ==================================================

#         self.mp_tasks = mp.tasks

#         self.BaseOptions = (
#             mp.tasks.BaseOptions
#         )

#         self.FaceDetector = (
#             mp.tasks.vision.FaceDetector
#         )

#         self.FaceDetectorOptions = (
#             mp.tasks.vision.FaceDetectorOptions
#         )

#         self.RunningMode = (
#             mp.tasks.vision.RunningMode
#         )

#         # ==================================================
#         # FACE DETECTOR
#         # ==================================================

#         options = self.FaceDetectorOptions(

#             base_options=self.BaseOptions(
#                 model_asset_path=model_path
#             ),

#             running_mode=self.RunningMode.IMAGE,

#             min_detection_confidence=0.5
#         )

#         self.face_detector = (
#             self.FaceDetector.create_from_options(
#                 options
#             )
#         )

#         # ==================================================
#         # SESSION METRICS
#         # ==================================================

#         self.frame_count = 0

#         self.face_visible_frames = 0

#         self.center_frames = 0

#         self.movement_frames = 0

#         self.start_time = None

#         self.started = False

#         # Previous face center
#         self.previous_center = None


#     # ======================================================
#     # START
#     # ======================================================

#     def start(self):

#         self.frame_count = 0

#         self.face_visible_frames = 0

#         self.center_frames = 0

#         self.movement_frames = 0

#         self.previous_center = None

#         self.start_time = time.time()

#         self.started = True


#     # ======================================================
#     # PROCESS FRAME
#     # ======================================================

#     def process_frame(self, frame):

#         if not self.started:

#             self.start()

#         self.frame_count += 1

#         output_frame = frame.copy()

#         height, width = frame.shape[:2]

#         # ==================================================
#         # OPENCV BGR → RGB
#         # ==================================================

#         rgb = cv2.cvtColor(
#             frame,
#             cv2.COLOR_BGR2RGB
#         )

#         # ==================================================
#         # MEDIA PIPE IMAGE
#         # ==================================================

#         mp_image = mp.Image(
#             image_format=(
#                 mp.ImageFormat.SRGB
#             ),
#             data=rgb
#         )

#         # ==================================================
#         # DETECT FACE
#         # ==================================================

#         detection_result = (
#             self.face_detector.detect(
#                 mp_image
#             )
#         )

#         faces = (
#             detection_result.detections
#         )

#         face_visible = len(faces) > 0

#         # ==================================================
#         # FACE PROCESSING
#         # ==================================================

#         head_direction = "unknown"

#         posture = "not_detected"

#         movement_detected = False

#         if face_visible:

#             self.face_visible_frames += 1

#             # Use strongest detection
#             detection = max(
#                 faces,
#                 key=lambda d: d.categories[0].score
#             )

#             bounding_box = (
#                 detection.bounding_box
#             )

#             x = bounding_box.origin_x

#             y = bounding_box.origin_y

#             w = bounding_box.width

#             h = bounding_box.height

#             # Keep coordinates inside frame
#             x = max(0, x)

#             y = max(0, y)

#             w = min(
#                 w,
#                 width - x
#             )

#             h = min(
#                 h,
#                 height - y
#             )

#             # ==================================================
#             # FACE CENTER
#             # ==================================================

#             center_x = x + w / 2

#             center_y = y + h / 2

#             current_center = np.array(
#                 [
#                     center_x,
#                     center_y
#                 ]
#             )

#             # ==================================================
#             # MOVEMENT
#             # ==================================================

#             if self.previous_center is not None:

#                 movement = np.linalg.norm(
#                     current_center
#                     - self.previous_center
#                 )

#                 normalized_movement = (
#                     movement
#                     / max(width, 1)
#                 )

#                 if normalized_movement > 0.01:

#                     movement_detected = True

#                     self.movement_frames += 1

#             self.previous_center = (
#                 current_center
#             )

#             # ==================================================
#             # HEAD DIRECTION
#             # ==================================================

#             face_center_ratio = (
#                 center_x / max(width, 1)
#             )

#             if face_center_ratio < 0.38:

#                 head_direction = "left"

#             elif face_center_ratio > 0.62:

#                 head_direction = "right"

#             else:

#                 head_direction = "center"

#             # ==================================================
#             # BASIC FRAMING / POSTURE SIGNAL
#             # ==================================================

#             face_vertical_ratio = (
#                 center_y / max(height, 1)
#             )

#             if (
#                 0.25
#                 <= face_vertical_ratio
#                 <= 0.70
#             ):

#                 posture = "centered"

#                 self.center_frames += 1

#             else:

#                 posture = "adjustment_needed"

#             # ==================================================
#             # DRAW FACE BOX
#             # ==================================================

#             cv2.rectangle(
#                 output_frame,

#                 (x, y),

#                 (x + w, y + h),

#                 (0, 255, 0),

#                 2
#             )

#             # Face center
#             cv2.circle(
#                 output_frame,

#                 (
#                     int(center_x),
#                     int(center_y)
#                 ),

#                 5,

#                 (0, 255, 0),

#                 -1
#             )

#             # ==================================================
#             # CONFIDENCE
#             # ==================================================

#             confidence = (
#                 detection.categories[0].score
#                 * 100
#             )

#             cv2.putText(
#                 output_frame,

#                 f"Detection: "
#                 f"{confidence:.1f}%",

#                 (20, 120),

#                 cv2.FONT_HERSHEY_SIMPLEX,

#                 0.6,

#                 (255, 255, 255),

#                 2
#             )

#         # ==================================================
#         # STATUS TEXT
#         # ==================================================

#         cv2.putText(
#             output_frame,

#             (
#                 "Face: Detected"
#                 if face_visible
#                 else "Face: Not detected"
#             ),

#             (20, 30),

#             cv2.FONT_HERSHEY_SIMPLEX,

#             0.7,

#             (255, 255, 255),

#             2
#         )

#         cv2.putText(
#             output_frame,

#             f"Head: {head_direction}",

#             (20, 60),

#             cv2.FONT_HERSHEY_SIMPLEX,

#             0.7,

#             (255, 255, 255),

#             2
#         )

#         cv2.putText(
#             output_frame,

#             f"Posture: {posture}",

#             (20, 90),

#             cv2.FONT_HERSHEY_SIMPLEX,

#             0.7,

#             (255, 255, 255),

#             2
#         )

#         return {

#             "frame":
#                 output_frame,

#             "face_visible":
#                 face_visible,

#             "head_direction":
#                 head_direction,

#             "movement_detected":
#                 movement_detected,

#             "posture":
#                 posture
#         }


#     # ======================================================
#     # FINAL METRICS
#     # ======================================================

#     def get_metrics(self):

#         total = max(
#             self.frame_count,
#             1
#         )

#         face_visibility = (
#             self.face_visible_frames
#             / total
#         ) * 100

#         centered_percentage = (
#             self.center_frames
#             / total
#         ) * 100

#         movement_percentage = (
#             self.movement_frames
#             / total
#         ) * 100

#         duration = 0

#         if self.start_time is not None:

#             duration = (
#                 time.time()
#                 - self.start_time
#             )

#         return {

#             "duration_seconds":
#                 round(duration, 2),

#             "frames_analyzed":
#                 self.frame_count,

#             "face_visibility_percentage":
#                 round(
#                     face_visibility,
#                     2
#                 ),

#             "centered_framing_percentage":
#                 round(
#                     centered_percentage,
#                     2
#                 ),

#             "movement_percentage":
#                 round(
#                     movement_percentage,
#                     2
#                 ),

#             "visual_analysis_note":
#                 (
#                     "These are webcam-derived "
#                     "observable signals. They are "
#                     "not definitive measurements "
#                     "of confidence, personality, "
#                     "honesty, or competence."
#                 )
#         }


#     # ======================================================
#     # RELEASE
#     # ======================================================

#     def release(self):

#         if self.face_detector is not None:

#             self.face_detector.close()

#         self.started = False


import cv2
import mediapipe as mp
import numpy as np
import time
import os
import threading


class VisualAnalyzer:
    """
    Browser webcam visual-signal analyzer.

    Designed to work with Streamlit WebRTC.

    Measures only observable visual signals:

        - Face detection
        - Face visibility
        - Face position
        - Approximate framing
        - Approximate movement

    These measurements must NOT be interpreted as
    definitive measurements of confidence, personality,
    honesty, competence, emotion, or ability.
    """

    def __init__(self):

        # =================================================
        # MODEL PATH
        # =================================================

        project_root = os.path.dirname(
            os.path.dirname(
                os.path.abspath(__file__)
            )
        )

        model_path = os.path.join(
            project_root,
            "models",
            "blaze_face_short_range.tflite"
        )

        if not os.path.exists(model_path):

            raise FileNotFoundError(

                "\nMediaPipe face model not found.\n\n"

                "Expected file:\n"

                f"{model_path}\n\n"

                "Create a 'models' folder and place:\n"

                "blaze_face_short_range.tflite\n"

                "inside it."
            )

        # =================================================
        # MEDIAPIPE
        # =================================================

        self.BaseOptions = (
            mp.tasks.BaseOptions
        )

        self.FaceDetector = (
            mp.tasks.vision.FaceDetector
        )

        self.FaceDetectorOptions = (
            mp.tasks.vision.FaceDetectorOptions
        )

        self.RunningMode = (
            mp.tasks.vision.RunningMode
        )

        # =================================================
        # FACE DETECTOR
        # =================================================

        options = self.FaceDetectorOptions(

            base_options=self.BaseOptions(
                model_asset_path=model_path
            ),

            running_mode=self.RunningMode.IMAGE,

            min_detection_confidence=0.5
        )

        self.face_detector = (
            self.FaceDetector.create_from_options(
                options
            )
        )

        # =================================================
        # STATE
        # =================================================

        self.lock = threading.Lock()

        self.frame_count = 0

        self.face_visible_frames = 0

        self.center_frames = 0

        self.movement_frames = 0

        self.start_time = None

        self.started = False

        self.previous_center = None

        self.last_result = None

        self.visual_error = None


    # =====================================================
    # START
    # =====================================================

    def start(self):

        with self.lock:

            self.frame_count = 0

            self.face_visible_frames = 0

            self.center_frames = 0

            self.movement_frames = 0

            self.previous_center = None

            self.last_result = None

            self.visual_error = None

            self.start_time = time.time()

            self.started = True


    # =====================================================
    # RESET QUESTION METRICS
    # =====================================================

    def reset_question_metrics(self):

        with self.lock:

            self.frame_count = 0

            self.face_visible_frames = 0

            self.center_frames = 0

            self.movement_frames = 0

            self.previous_center = None

            self.last_result = None

            self.visual_error = None

            self.start_time = time.time()

            self.started = True


    # =====================================================
    # PROCESS FRAME
    # =====================================================

    def process_frame(self, frame):

        if frame is None:

            return {
                "frame": frame,
                "face_visible": False,
                "head_direction": "unknown",
                "movement_detected": False,
                "posture": "not_detected"
            }

        if not self.started:

            self.start()

        try:

            with self.lock:

                self.frame_count += 1

            output_frame = frame.copy()

            height, width = frame.shape[:2]

            # =============================================
            # BGR -> RGB
            # =============================================

            rgb = cv2.cvtColor(
                frame,
                cv2.COLOR_BGR2RGB
            )

            # =============================================
            # MEDIAPIPE IMAGE
            # =============================================

            mp_image = mp.Image(

                image_format=(
                    mp.ImageFormat.SRGB
                ),

                data=rgb
            )

            # =============================================
            # FACE DETECTION
            # =============================================

            detection_result = (
                self.face_detector.detect(
                    mp_image
                )
            )

            faces = (
                detection_result.detections
            )

            face_visible = (
                len(faces) > 0
            )

            head_direction = "unknown"

            posture = "not_detected"

            movement_detected = False

            # =============================================
            # FACE PROCESSING
            # =============================================

            if face_visible:

                with self.lock:

                    self.face_visible_frames += 1

                # -----------------------------------------
                # Strongest face
                # -----------------------------------------

                detection = max(

                    faces,

                    key=lambda d:
                    d.categories[0].score
                )

                bounding_box = (
                    detection.bounding_box
                )

                x = int(
                    bounding_box.origin_x
                )

                y = int(
                    bounding_box.origin_y
                )

                w = int(
                    bounding_box.width
                )

                h = int(
                    bounding_box.height
                )

                # -----------------------------------------
                # Clamp
                # -----------------------------------------

                x = max(
                    0,
                    min(x, width - 1)
                )

                y = max(
                    0,
                    min(y, height - 1)
                )

                w = max(
                    1,
                    min(w, width - x)
                )

                h = max(
                    1,
                    min(h, height - y)
                )

                # -----------------------------------------
                # CENTER
                # -----------------------------------------

                center_x = (
                    x + w / 2
                )

                center_y = (
                    y + h / 2
                )

                current_center = np.array(

                    [
                        center_x,
                        center_y
                    ],

                    dtype=float
                )

                # -----------------------------------------
                # MOVEMENT
                # -----------------------------------------

                previous_center = (
                    self.previous_center
                )

                if previous_center is not None:

                    movement = np.linalg.norm(

                        current_center
                        - previous_center
                    )

                    normalized_movement = (

                        movement
                        / max(width, 1)
                    )

                    if normalized_movement > 0.01:

                        movement_detected = True

                        with self.lock:

                            self.movement_frames += 1

                self.previous_center = (
                    current_center
                )

                # -----------------------------------------
                # HEAD / FACE POSITION
                # -----------------------------------------

                face_center_ratio = (

                    center_x
                    / max(width, 1)
                )

                if face_center_ratio < 0.38:

                    head_direction = "left"

                elif face_center_ratio > 0.62:

                    head_direction = "right"

                else:

                    head_direction = "center"

                # -----------------------------------------
                # FRAMING
                # -----------------------------------------

                face_vertical_ratio = (

                    center_y
                    / max(height, 1)
                )

                if (

                    0.25
                    <= face_vertical_ratio
                    <= 0.70

                ):

                    posture = "centered"

                    with self.lock:

                        self.center_frames += 1

                else:

                    posture = "adjustment_needed"

                # -----------------------------------------
                # FACE BOX
                # -----------------------------------------

                cv2.rectangle(

                    output_frame,

                    (x, y),

                    (x + w, y + h),

                    (0, 255, 0),

                    2
                )

                # -----------------------------------------
                # FACE CENTER
                # -----------------------------------------

                cv2.circle(

                    output_frame,

                    (
                        int(center_x),
                        int(center_y)
                    ),

                    5,

                    (0, 255, 0),

                    -1
                )

                # -----------------------------------------
                # DETECTION CONFIDENCE
                # -----------------------------------------

                confidence = (

                    detection.categories[0].score
                    * 100
                )

                cv2.putText(

                    output_frame,

                    f"Detection: "
                    f"{confidence:.1f}%",

                    (20, 120),

                    cv2.FONT_HERSHEY_SIMPLEX,

                    0.6,

                    (255, 255, 255),

                    2
                )

            # =================================================
            # STATUS
            # =================================================

            cv2.putText(

                output_frame,

                (
                    "Face: Detected"
                    if face_visible
                    else "Face: Not detected"
                ),

                (20, 30),

                cv2.FONT_HERSHEY_SIMPLEX,

                0.7,

                (255, 255, 255),

                2
            )

            cv2.putText(

                output_frame,

                f"Head: {head_direction}",

                (20, 60),

                cv2.FONT_HERSHEY_SIMPLEX,

                0.7,

                (255, 255, 255),

                2
            )

            cv2.putText(

                output_frame,

                f"Framing: {posture}",

                (20, 90),

                cv2.FONT_HERSHEY_SIMPLEX,

                0.7,

                (255, 255, 255),

                2
            )

            result = {

                "frame":
                    output_frame,

                "face_visible":
                    face_visible,

                "head_direction":
                    head_direction,

                "movement_detected":
                    movement_detected,

                "posture":
                    posture
            }

            self.last_result = result

            return result

        except Exception as error:

            self.visual_error = str(error)

            return {

                "frame":
                    frame,

                "face_visible":
                    False,

                "head_direction":
                    "unknown",

                "movement_detected":
                    False,

                "posture":
                    "error"
            }


    # =====================================================
    # METRICS
    # =====================================================

    def get_metrics(self):

        with self.lock:

            total = max(
                self.frame_count,
                1
            )

            face_visibility = (

                self.face_visible_frames
                / total
            ) * 100

            centered_percentage = (

                self.center_frames
                / total
            ) * 100

            movement_percentage = (

                self.movement_frames
                / total
            ) * 100

            duration = 0

            if self.start_time is not None:

                duration = (

                    time.time()
                    - self.start_time
                )

            return {

                "duration_seconds":
                    round(
                        duration,
                        2
                    ),

                "frames_analyzed":
                    self.frame_count,

                "face_visibility_percentage":
                    round(
                        face_visibility,
                        2
                    ),

                "centered_framing_percentage":
                    round(
                        centered_percentage,
                        2
                    ),

                "movement_percentage":
                    round(
                        movement_percentage,
                        2
                    ),

                "visual_analysis_note":
                    (
                        "These are webcam-derived "
                        "observable signals. They are "
                        "not definitive measurements "
                        "of confidence, personality, "
                        "honesty, or competence."
                    )
            }


    # =====================================================
    # RELEASE
    # =====================================================

    def release(self):

        with self.lock:

            self.started = False

        if self.face_detector is not None:

            try:

                self.face_detector.close()

            except Exception:
                pass