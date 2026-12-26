import html
import os
from datetime import datetime


class ReportGenerator:
    """
    Generates a polished HTML version of the final
    interview report.

    The JSON report remains the machine-readable source.
    This HTML report is intended for the candidate/school
    project demonstration.
    """

    def __init__(self, report):

        self.report = report or {}

    # =========================================================
    # HELPERS
    # =========================================================

    @staticmethod
    def esc(value):

        if value is None:
            return ""

        return html.escape(
            str(value)
        )

    @staticmethod
    def format_seconds(value):

        if value is None:
            return "N/A"

        try:

            seconds = float(value)

        except (
            TypeError,
            ValueError
        ):

            return "N/A"

        if seconds < 60:

            return f"{seconds:.1f} sec"

        minutes = int(seconds // 60)
        remaining = int(seconds % 60)

        return (
            f"{minutes} min "
            f"{remaining} sec"
        )

    @staticmethod
    def score_class(score):

        try:

            score = float(score)

        except (
            TypeError,
            ValueError
        ):

            return ""

        if score >= 85:
            return "excellent"

        if score >= 70:
            return "good"

        if score >= 55:
            return "average"

        return "needs-work"

    @staticmethod
    def display_category(category):

        return (
            category
            .replace("_", " ")
            .title()
        )

    def list_html(self, values):

        if not values:
            return "<p class='muted'>None recorded.</p>"

        output = "<ul>"

        for value in values:

            output += (
                f"<li>{self.esc(value)}</li>"
            )

        output += "</ul>"

        return output

    # =========================================================
    # SCORE CARD
    # =========================================================

    def score_card(
        self,
        label,
        value
    ):

        score = self.esc(value)

        css_class = self.score_class(
            value
        )

        return f"""
        <div class="score-card">
            <div class="score-label">
                {self.esc(label)}
            </div>

            <div class="score-value {css_class}">
                {score}
            </div>

            <div class="score-max">
                / 100
            </div>
        </div>
        """

    # =========================================================
    # RESUME SECTION
    # =========================================================

    def resume_section(self):

        resume = self.report.get(
            "resume",
            {}
        )

        if not resume:
            return ""

        skills = resume.get(
            "skills",
            []
        )

        if isinstance(skills, list):

            skills_html = " ".join(

                f"<span class='tag'>"
                f"{self.esc(skill)}"
                f"</span>"

                for skill in skills
            )

        else:

            skills_html = (
                f"<p>{self.esc(skills)}</p>"
            )

        return f"""
        <section class="section">

            <div class="section-title">
                <span>📄</span>
                Resume Profile
            </div>

            <div class="resume-grid">

                <div>
                    <h3>Summary</h3>
                    <p>
                        {self.esc(
                            resume.get(
                                "summary",
                                ""
                            )
                        ) or "Not available."}
                    </p>
                </div>

                <div>
                    <h3>Skills</h3>
                    <div class="tags">
                        {skills_html or "Not available."}
                    </div>
                </div>

                <div>
                    <h3>Projects</h3>
                    <p>
                        {self.esc(
                            resume.get(
                                "projects",
                                ""
                            )
                        ) or "Not available."}
                    </p>
                </div>

                <div>
                    <h3>Experience</h3>
                    <p>
                        {self.esc(
                            resume.get(
                                "experience",
                                ""
                            )
                        ) or "Not available."}
                    </p>
                </div>

                <div>
                    <h3>Education</h3>
                    <p>
                        {self.esc(
                            resume.get(
                                "education",
                                ""
                            )
                        ) or "Not available."}
                    </p>
                </div>

                <div>
                    <h3>Certifications</h3>
                    <p>
                        {self.esc(
                            resume.get(
                                "certifications",
                                ""
                            )
                        ) or "Not available."}
                    </p>
                </div>

            </div>

        </section>
        """

    # =========================================================
    # QUESTION HISTORY
    # =========================================================

    def question_history_section(self):

        history = self.report.get(
            "question_history",
            []
        )

        if not history:
            return ""

        cards = ""

        for item in history:

            number = item.get(
                "question_number",
                ""
            )

            question = item.get(
                "question",
                ""
            )

            answer = item.get(
                "answer",
                ""
            )

            source = item.get(
                "answer_source",
                "typed"
            )

            response_time = item.get(
                "response_time_seconds"
            )

            analysis = item.get(
                "analysis",
                {}
            )

            visual = item.get(
                "visual_metrics",
                {}
            )

            overall = analysis.get(
                "overall",
                0
            )

            source_label = (
                "🎤 Speech-to-Text"
                if source == "speech_to_text"
                else "⌨️ Typed Answer"
            )

            strengths = analysis.get(
                "strengths",
                []
            )

            improvements = analysis.get(
                "improvements",
                []
            )

            cards += f"""
            <div class="question-card">

                <div class="question-header">

                    <div>
                        <span class="question-number">
                            Question {self.esc(number)}
                        </span>

                        <span class="answer-source">
                            {source_label}
                        </span>
                    </div>

                    <div class="question-score">
                        {self.esc(overall)} / 100
                    </div>

                </div>

                <h3>
                    {self.esc(question)}
                </h3>

                <div class="answer-box">

                    <div class="small-label">
                        Candidate Answer
                    </div>

                    <p>
                        {self.esc(answer)}
                    </p>

                </div>

                <div class="question-meta">

                    <span>
                        ⏱️
                        {self.format_seconds(
                            response_time
                        )}
                    </span>

                </div>

                <div class="analysis-grid">
        """

            categories = [
                "technical_correctness",
                "relevance",
                "depth",
                "logical_reasoning",
                "completeness",
                "communication"
            ]

            for category in categories:

                value = analysis.get(
                    category,
                    0
                )

                cards += f"""
                    <div class="mini-score">
                        <span>
                            {self.esc(
                                self.display_category(
                                    category
                                )
                            )}
                        </span>

                        <strong>
                            {self.esc(value)}
                        </strong>
                    </div>
                """

            cards += """
                </div>
            """

            if strengths:

                cards += """
                <div class="feedback strengths">
                    <strong>Strengths</strong>
                    """

                cards += self.list_html(
                    strengths
                )

                cards += """
                </div>
                """

            if improvements:

                cards += """
                <div class="feedback improvements">
                    <strong>Areas for Improvement</strong>
                    """

                cards += self.list_html(
                    improvements
                )

                cards += """
                </div>
                """

            if visual:

                face = visual.get(
                    "face_visibility_percentage"
                )

                centered = visual.get(
                    "centered_framing_percentage"
                )

                movement = visual.get(
                    "movement_percentage"
                )

                cards += f"""
                <div class="visual-inline">

                    <strong>
                        📷 Visual Signals
                    </strong>

                    <span>
                        Face Visible:
                        {self.esc(face)}
                        %
                    </span>

                    <span>
                        Centered:
                        {self.esc(centered)}
                        %
                    </span>

                    <span>
                        Movement:
                        {self.esc(movement)}
                        %
                    </span>

                </div>
                """

            cards += """
            </div>
            """

        return f"""
        <section class="section">

            <div class="section-title">
                <span>📝</span>
                Question-by-Question Analysis
            </div>

            {cards}

        </section>
        """

    # =========================================================
    # COMPLETE HTML
    # =========================================================

    def generate_html(self):

        candidate = self.report.get(
            "candidate",
            {}
        )

        interview = self.report.get(
            "interview",
            {}
        )

        performance = self.report.get(
            "overall_performance",
            {}
        )

        timing = self.report.get(
            "response_timing",
            {}
        )

        voice = self.report.get(
            "voice_analysis",
            {}
        )

        visual = self.report.get(
            "visual_analysis",
            {}
        )

        assessment = self.report.get(
            "final_assessment",
            {}
        )

        category_scores = performance.get(
            "category_scores",
            {}
        )

        average_score = performance.get(
            "average_score",
            0
        )

        visual_metrics = visual.get(
            "metrics",
            {}
        )

        visual_available = visual.get(
            "available",
            False
        )

        generated_at = self.report.get(
            "generated_at",
            datetime.now().isoformat()
        )

        category_cards = ""

        for category, score in category_scores.items():

            category_cards += self.score_card(
                self.display_category(category),
                score
            )

        if not category_cards:

            category_cards = (
                "<p>No category scores available.</p>"
            )

        if visual_available:

            visual_html = f"""
            <div class="visual-grid">

                <div class="visual-card">
                    <span>Face Visible</span>
                    <strong>
                        {self.esc(
                            visual_metrics.get(
                                "face_visibility_percentage",
                                "N/A"
                            )
                        )}%
                    </strong>
                </div>

                <div class="visual-card">
                    <span>Centered Framing</span>
                    <strong>
                        {self.esc(
                            visual_metrics.get(
                                "centered_framing_percentage",
                                "N/A"
                            )
                        )}%
                    </strong>
                </div>

                <div class="visual-card">
                    <span>Movement</span>
                    <strong>
                        {self.esc(
                            visual_metrics.get(
                                "movement_percentage",
                                "N/A"
                            )
                        )}%
                    </strong>
                </div>

            </div>

            <p class="disclaimer">
                {self.esc(
                    visual.get(
                        "note",
                        ""
                    )
                )}
            </p>
            """

        else:

            visual_html = """
            <div class="unavailable">
                📷 Visual analysis was not available for
                this interview. The interview itself was
                completed normally.
            </div>
            """

        html_document = f"""
<!DOCTYPE html>

<html lang="en">

<head>

<meta charset="UTF-8">

<meta name="viewport"
      content="width=device-width, initial-scale=1.0">

<title>
    AI Interview Report -
    {self.esc(candidate.get("name", "Candidate"))}
</title>

<style>

* {{
    box-sizing: border-box;
}}

body {{
    margin: 0;
    font-family:
        Inter,
        -apple-system,
        BlinkMacSystemFont,
        "Segoe UI",
        sans-serif;

    background: #f4f6f9;
    color: #172033;
    line-height: 1.6;
}}

.container {{
    max-width: 1100px;
    margin: 0 auto;
    padding: 30px 20px 60px;
}}

.hero {{
    background: linear-gradient(
        135deg,
        #172033,
        #293b63
    );

    color: white;
    border-radius: 20px;
    padding: 38px;
    margin-bottom: 24px;
}}

.hero h1 {{
    margin: 0 0 8px;
    font-size: 32px;
}}

.hero p {{
    margin: 5px 0;
    opacity: .9;
}}

.hero-meta {{
    display: flex;
    flex-wrap: wrap;
    gap: 10px;
    margin-top: 22px;
}}

.badge {{
    padding: 7px 12px;
    border-radius: 999px;
    background: rgba(255,255,255,.12);
    font-size: 13px;
}}

.section {{
    background: white;
    border-radius: 18px;
    padding: 28px;
    margin-bottom: 22px;
    box-shadow:
        0 4px 18px rgba(20,30,50,.06);
}}

.section-title {{
    font-size: 21px;
    font-weight: 700;
    margin-bottom: 22px;
    display: flex;
    gap: 10px;
    align-items: center;
}}

.performance-top {{
    display: grid;
    grid-template-columns:
        1.2fr 1fr 1fr;
    gap: 18px;
    margin-bottom: 20px;
}}

.big-score {{
    background: #f4f6f9;
    border-radius: 16px;
    padding: 24px;
    text-align: center;
}}

.big-score .label {{
    font-size: 14px;
    color: #6d778b;
}}

.big-score .value {{
    font-size: 48px;
    font-weight: 800;
    margin: 8px 0;
}}

.big-score .max {{
    color: #7d8799;
}}

.highlight {{
    border-radius: 16px;
    padding: 22px;
    background: #f4f6f9;
}}

.highlight-label {{
    color: #707b8d;
    font-size: 13px;
}}

.highlight-value {{
    font-size: 20px;
    font-weight: 700;
    margin-top: 5px;
}}

.score-grid {{
    display: grid;
    grid-template-columns:
        repeat(3, 1fr);
    gap: 14px;
}}

.score-card {{
    background: #f7f8fa;
    border-radius: 14px;
    padding: 18px;
}}

.score-label {{
    font-size: 13px;
    color: #6c7688;
}}

.score-value {{
    font-size: 27px;
    font-weight: 800;
    margin-top: 5px;
}}

.score-max {{
    font-size: 12px;
    color: #929aaa;
}}

.excellent {{
    color: #157347;
}}

.good {{
    color: #2463a8;
}}

.average {{
    color: #996c00;
}}

.needs-work {{
    color: #b42318;
}}

.resume-grid {{
    display: grid;
    grid-template-columns:
        repeat(2, 1fr);
    gap: 22px;
}}

.resume-grid > div {{
    background: #f7f8fa;
    padding: 18px;
    border-radius: 14px;
}}

.resume-grid h3 {{
    margin-top: 0;
}}

.tags {{
    display: flex;
    flex-wrap: wrap;
    gap: 7px;
}}

.tag {{
    background: #e9edf5;
    border-radius: 999px;
    padding: 5px 10px;
    font-size: 12px;
}}

.question-card {{
    border: 1px solid #e3e7ed;
    border-radius: 16px;
    padding: 22px;
    margin-bottom: 18px;
}}

.question-header {{
    display: flex;
    justify-content: space-between;
    gap: 15px;
    align-items: center;
}}

.question-number {{
    font-weight: 700;
}}

.answer-source {{
    margin-left: 10px;
    font-size: 12px;
    color: #667085;
}}

.question-score {{
    font-size: 20px;
    font-weight: 800;
}}

.answer-box {{
    background: #f7f8fa;
    border-radius: 12px;
    padding: 17px;
    margin: 15px 0;
}}

.small-label {{
    font-size: 12px;
    font-weight: 700;
    color: #6b7280;
    text-transform: uppercase;
}}

.question-meta {{
    color: #667085;
    font-size: 13px;
    margin-bottom: 15px;
}}

.analysis-grid {{
    display: grid;
    grid-template-columns:
        repeat(3, 1fr);
    gap: 8px;
}}

.mini-score {{
    display: flex;
    justify-content: space-between;
    background: #f7f8fa;
    padding: 10px 12px;
    border-radius: 9px;
    font-size: 12px;
}}

.feedback {{
    margin-top: 15px;
    padding: 14px 17px;
    border-radius: 10px;
}}

.feedback ul {{
    margin-bottom: 0;
}}

.strengths {{
    background: #eef8f2;
}}

.improvements {{
    background: #fff5ed;
}}

.visual-inline {{
    display: flex;
    flex-wrap: wrap;
    gap: 15px;
    margin-top: 15px;
    padding-top: 15px;
    border-top: 1px solid #e6e8ec;
    font-size: 13px;
}}

.visual-grid {{
    display: grid;
    grid-template-columns:
        repeat(3, 1fr);
    gap: 15px;
}}

.visual-card {{
    background: #f7f8fa;
    border-radius: 14px;
    padding: 22px;
    text-align: center;
}}

.visual-card span {{
    display: block;
    color: #667085;
    font-size: 13px;
}}

.visual-card strong {{
    display: block;
    font-size: 29px;
    margin-top: 5px;
}}

.disclaimer {{
    color: #667085;
    font-size: 12px;
    margin-top: 18px;
}}

.unavailable {{
    padding: 18px;
    background: #f7f8fa;
    border-radius: 12px;
    color: #667085;
}}

.assessment {{
    background: #f7f8fa;
    border-radius: 14px;
    padding: 20px;
    font-size: 16px;
}}

.two-column {{
    display: grid;
    grid-template-columns:
        repeat(2, 1fr);
    gap: 18px;
}}

.info-card {{
    background: #f7f8fa;
    border-radius: 14px;
    padding: 20px;
}}

.info-card strong {{
    display: block;
    font-size: 24px;
    margin-top: 5px;
}}

.muted {{
    color: #7b8494;
}}

.footer {{
    text-align: center;
    color: #7b8494;
    font-size: 12px;
    margin-top: 30px;
}}

@media(max-width: 750px) {{

    .performance-top,
    .score-grid,
    .resume-grid,
    .visual-grid,
    .two-column {{
        grid-template-columns: 1fr;
    }}

    .analysis-grid {{
        grid-template-columns: 1fr;
    }}

    .hero {{
        padding: 25px;
    }}

}}

</style>

</head>

<body>

<div class="container">

    <div class="hero">

        <h1>
            Advanced AI Interview Simulator
        </h1>

        <p>
            Final Interview Performance Report
        </p>

        <div class="hero-meta">

            <span class="badge">
                Candidate:
                {self.esc(
                    candidate.get(
                        "name",
                        "N/A"
                    )
                )}
            </span>

            <span class="badge">
                Role:
                {self.esc(
                    candidate.get(
                        "target_role",
                        "N/A"
                    )
                )}
            </span>

            <span class="badge">
                Type:
                {self.esc(
                    interview.get(
                        "type",
                        "N/A"
                    )
                )}
            </span>

            <span class="badge">
                Questions:
                {self.esc(
                    interview.get(
                        "questions_answered",
                        0
                    )
                )}
                /
                {self.esc(
                    interview.get(
                        "total_questions",
                        0
                    )
                )}
            </span>

        </div>

    </div>

    <!-- PERFORMANCE -->

    <section class="section">

        <div class="section-title">
            <span>📊</span>
            Overall Performance
        </div>

        <div class="performance-top">

            <div class="big-score">

                <div class="label">
                    Average Interview Score
                </div>

                <div class="value">
                    {self.esc(average_score)}
                </div>

                <div class="max">
                    out of 100
                </div>

            </div>

            <div class="highlight">

                <div class="highlight-label">
                    Strongest Area
                </div>

                <div class="highlight-value">
                    {self.esc(
                        performance.get(
                            "strongest_area",
                            "N/A"
                        )
                    )}
                </div>

            </div>

            <div class="highlight">

                <div class="highlight-label">
                    Area to Improve
                </div>

                <div class="highlight-value">
                    {self.esc(
                        performance.get(
                            "weakest_area",
                            "N/A"
                        )
                    )}
                </div>

            </div>

        </div>

        <h3>
            Evaluation Categories
        </h3>

        <div class="score-grid">

            {category_cards}

        </div>

    </section>

    <!-- INTERVIEW DETAILS -->

    <section class="section">

        <div class="section-title">
            <span>🎯</span>
            Interview Details
        </div>

        <div class="two-column">

            <div class="info-card">
                Interview Type
                <strong>
                    {self.esc(
                        interview.get(
                            "type",
                            "N/A"
                        )
                    )}
                </strong>
            </div>

            <div class="info-card">
                Difficulty
                <strong>
                    {self.esc(
                        interview.get(
                            "starting_difficulty",
                            "N/A"
                        )
                    )}
                    →
                    {self.esc(
                        interview.get(
                            "final_difficulty",
                            "N/A"
                        )
                    )}
                </strong>
            </div>

            <div class="info-card">
                Interview Duration
                <strong>
                    {self.format_seconds(
                        interview.get(
                            "duration_seconds"
                        )
                    )}
                </strong>
            </div>

            <div class="info-card">
                Average Response Time
                <strong>
                    {self.format_seconds(
                        timing.get(
                            "average_response_time_seconds"
                        )
                    )}
                </strong>
            </div>

        </div>

    </section>

    <!-- RESUME -->

    {self.resume_section()}

    <!-- VOICE -->

    <section class="section">

        <div class="section-title">
            <span>🎤</span>
            Voice & Transcript Analysis
        </div>

        <div class="two-column">

            <div class="info-card">
                Speech-to-Text Answers
                <strong>
                    {self.esc(
                        voice.get(
                            "speech_to_text_answers",
                            0
                        )
                    )}
                </strong>
            </div>

            <div class="info-card">
                Typed Answers
                <strong>
                    {self.esc(
                        voice.get(
                            "typed_answers",
                            0
                        )
                    )}
                </strong>
            </div>

        </div>

        <p class="muted">
            Voice answers are stored using the
            speech-to-text transcript. Additional
            acoustic metrics are displayed only when
            actually measured by the application.
        </p>

    </section>

    <!-- VISUAL -->

    <section class="section">

        <div class="section-title">
            <span>📷</span>
            Visual Session Analysis
        </div>

        {visual_html}

    </section>

    <!-- QUESTIONS -->

    {self.question_history_section()}

    <!-- FINAL ASSESSMENT -->

    <section class="section">

        <div class="section-title">
            <span>🏆</span>
            Final Assessment
        </div>

        <div class="assessment">

            <strong>
                Recommendation
            </strong>

            <p>
                {self.esc(
                    assessment.get(
                        "recommendation",
                        ""
                    )
                )}
            </p>

        </div>

        <div class="two-column">

            <div class="info-card">

                <h3>
                    Strengths
                </h3>

                {self.list_html(
                    assessment.get(
                        "strengths",
                        []
                    )
                )}

            </div>

            <div class="info-card">

                <h3>
                    Areas for Improvement
                </h3>

                {self.list_html(
                    assessment.get(
                        "areas_for_improvement",
                        []
                    )
                )}

            </div>

        </div>

    </section>

    <div class="footer">

        Generated by Advanced AI Interview Simulator
        <br>

        Report generated:
        {self.esc(generated_at)}

    </div>

</div>

</body>

</html>
"""

        return html_document

    # =========================================================
    # SAVE HTML
    # =========================================================

    def save_html(
        self,
        directory="reports"
    ):

        os.makedirs(
            directory,
            exist_ok=True
        )

        candidate = self.report.get(
            "candidate",
            {}
        )

        name = candidate.get(
            "name",
            "candidate"
        )

        safe_name = "".join(

            character
            if character.isalnum()
            else "_"

            for character in name
        ).strip("_")

        if not safe_name:
            safe_name = "candidate"

        timestamp = datetime.now().strftime(
            "%Y%m%d_%H%M%S"
        )

        filename = (
            f"{safe_name}_"
            f"{timestamp}_report.html"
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

            file.write(
                self.generate_html()
            )

        return filepath