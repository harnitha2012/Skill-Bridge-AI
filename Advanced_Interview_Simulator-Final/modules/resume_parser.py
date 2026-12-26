
import os
import re

from PyPDF2 import PdfReader
from docx import Document


class ResumeParser:

    # =========================================================
    # INITIALIZATION
    # =========================================================

    def __init__(self, file_path):

        self.file_path = file_path

        if not os.path.exists(self.file_path):

            raise FileNotFoundError(
                f"Resume file not found:\n{self.file_path}"
            )

        self.extension = (
            os.path.splitext(
                self.file_path
            )[1]
            .lower()
        )


    # =========================================================
    # MAIN PARSER
    # =========================================================

    def parse(self):

        raw_text = self.extract_text()

        cleaned_text = self.clean_text(
            raw_text
        )

        sections = self.extract_sections(
            cleaned_text
        )

        skills = self.extract_skills(
            sections,
            cleaned_text
        )

        profile = {

            "file_name":
                os.path.basename(
                    self.file_path
                ),

            "candidate_name":
                self.extract_candidate_name(
                    cleaned_text
                ),

            "summary":
                sections.get(
                    "summary",
                    ""
                ),

            "skills":
                skills,

            "projects":
                sections.get(
                    "projects",
                    ""
                ),

            "experience":
                sections.get(
                    "experience",
                    ""
                ),

            "education":
                sections.get(
                    "education",
                    ""
                ),

            "certifications":
                sections.get(
                    "certifications",
                    ""
                ),

            "raw_text":
                cleaned_text,

            "sections":
                sections
        }

        return profile


    # =========================================================
    # EXTRACT TEXT
    # =========================================================

    def extract_text(self):

        if self.extension == ".pdf":

            return self._read_pdf()

        elif self.extension == ".docx":

            return self._read_docx()

        elif self.extension == ".txt":

            return self._read_txt()

        else:

            raise ValueError(
                "Unsupported resume format.\n"
                "Supported formats: PDF, DOCX, TXT"
            )


    # =========================================================
    # PDF
    # =========================================================

    def _read_pdf(self):

        reader = PdfReader(
            self.file_path
        )

        pages = []

        for page in reader.pages:

            text = page.extract_text()

            if text:

                pages.append(text)

        return "\n".join(pages)


    # =========================================================
    # DOCX
    # =========================================================

    def _read_docx(self):

        document = Document(
            self.file_path
        )

        paragraphs = []

        for paragraph in document.paragraphs:

            text = paragraph.text.strip()

            if text:

                paragraphs.append(text)

        return "\n".join(
            paragraphs
        )


    # =========================================================
    # TXT
    # =========================================================

    def _read_txt(self):

        with open(
            self.file_path,
            "r",
            encoding="utf-8"
        ) as file:

            return file.read()


    # =========================================================
    # CLEAN TEXT
    # =========================================================

    def clean_text(self, text):

        # Normalize line endings

        text = re.sub(
            r"\r\n?",
            "\n",
            text
        )

        # Remove excessive spaces

        text = re.sub(
            r"[ \t]+",
            " ",
            text
        )

        # Remove excessive blank lines

        text = re.sub(
            r"\n{3,}",
            "\n\n",
            text
        )

        return text.strip()


    # =========================================================
    # FIND RESUME SECTIONS
    # =========================================================

    def extract_sections(self, text):

        lines = [
            line.strip()
            for line in text.splitlines()
            if line.strip()
        ]

        section_patterns = {

            "summary": [
                "summary",
                "professional summary",
                "profile",
                "objective",
                "career objective"
            ],

            "skills": [
                "skills",
                "technical skills",
                "technical skill",
                "core skills",
                "key skills",
                "technologies",
                "technical expertise"
            ],

            "projects": [
                "projects",
                "academic projects",
                "personal projects",
                "project experience"
            ],

            "experience": [
                "experience",
                "work experience",
                "professional experience",
                "employment",
                "employment history",
                "internship",
                "internships"
            ],

            "education": [
                "education",
                "academic background",
                "educational background"
            ],

            "certifications": [
                "certifications",
                "certificates",
                "licenses"
            ]
        }

        sections = {}

        current_section = None

        for line in lines:

            normalized = (
                line
                .lower()
                .strip()
                .rstrip(":")
            )

            detected_section = None

            for section_name, patterns in section_patterns.items():

                if normalized in patterns:

                    detected_section = section_name

                    break

            if detected_section:

                current_section = (
                    detected_section
                )

                sections.setdefault(
                    current_section,
                    []
                )

                continue

            if current_section:

                sections.setdefault(
                    current_section,
                    []
                )

                sections[
                    current_section
                ].append(line)


        # Convert lists to text

        final_sections = {}

        for key, value in sections.items():

            final_sections[key] = "\n".join(
                value
            ).strip()

        return final_sections


    # =========================================================
    # EXTRACT CANDIDATE NAME
    # =========================================================

    def extract_candidate_name(self, text):

        lines = [
            line.strip()
            for line in text.splitlines()
            if line.strip()
        ]

        if not lines:

            return ""


        # Usually the first line of a resume
        # is the candidate's name.

        first_line = lines[0]

        # Avoid treating obvious headings as names.

        forbidden = {

            "resume",
            "curriculum vitae",
            "cv",
            "profile",
            "summary",
            "objective"
        }

        if first_line.lower() in forbidden:

            if len(lines) > 1:

                return lines[1]

            return ""

        return first_line


    # =========================================================
    # SKILL EXTRACTION
    # =========================================================

    def extract_skills(
        self,
        sections,
        full_text
    ):

        skill_text = sections.get(
            "skills",
            ""
        )

        # Common technologies.
        # This is NOT a restricted question database.
        # It is only a local extraction aid.

        known_skills = [

            "Python",
            "Java",
            "C",
            "C++",
            "C#",
            "JavaScript",
            "TypeScript",
            "HTML",
            "CSS",
            "React",
            "Angular",
            "Vue",
            "Node.js",
            "Express",
            "Django",
            "Flask",
            "FastAPI",

            "SQL",
            "MySQL",
            "PostgreSQL",
            "MongoDB",
            "Oracle",
            "SQLite",

            "Pandas",
            "NumPy",
            "Matplotlib",
            "Seaborn",
            "Scikit-learn",
            "TensorFlow",
            "PyTorch",
            "Keras",

            "Machine Learning",
            "Deep Learning",
            "Natural Language Processing",
            "NLP",
            "Computer Vision",

            "Git",
            "GitHub",
            "Docker",
            "Kubernetes",
            "AWS",
            "Azure",
            "GCP",

            "REST API",
            "REST APIs",
            "API",

            "Power BI",
            "Tableau",
            "Excel",

            "Linux",
            "Windows",

            "Data Structures",
            "Algorithms",
            "OOP",
            "Object Oriented Programming"
        ]

        combined_text = (
            skill_text
            + "\n"
            + full_text
        )

        found = []

        for skill in known_skills:

            pattern = re.escape(
                skill
            )

            if re.search(
                pattern,
                combined_text,
                re.IGNORECASE
            ):

                if skill not in found:

                    found.append(
                        skill
                    )

        return found


    # =========================================================
    # PROJECT LIST
    # =========================================================

    def get_projects(self):

        project_text = self.parse().get(
            "projects",
            ""
        )

        if not project_text:

            return []

        return [
            line.strip()
            for line in project_text.splitlines()
            if line.strip()
        ]


    # =========================================================
    # EXPERIENCE LIST
    # =========================================================

    def get_experience(self):

        experience_text = self.parse().get(
            "experience",
            ""
        )

        if not experience_text:

            return []

        return [
            line.strip()
            for line in experience_text.splitlines()
            if line.strip()
        ]

