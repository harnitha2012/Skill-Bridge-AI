import sqlite3
from pathlib import Path

# =========================================================
# DATABASE LOCATION
# =========================================================

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = BASE_DIR / "data"

DATA_DIR.mkdir(
    exist_ok=True
)

DATABASE_PATH = DATA_DIR / "skillbridge.db"


# =========================================================
# DATABASE CONNECTION
# =========================================================

def get_connection():

    connection = sqlite3.connect(
        DATABASE_PATH
    )

    connection.row_factory = sqlite3.Row

    return connection


# =========================================================
# INITIALIZE DATABASE
# =========================================================

def initialize_database():

    connection = get_connection()

    cursor = connection.cursor()

    # =====================================================
    # STUDENTS
    # =====================================================

    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS students (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            name TEXT NOT NULL,

            class_level TEXT,

            school TEXT,

            target_career TEXT,

            experience_level TEXT,

            python INTEGER DEFAULT 0,

            sql INTEGER DEFAULT 0,

            machine_learning INTEGER DEFAULT 0,

            data_analysis INTEGER DEFAULT 0,

            communication INTEGER DEFAULT 0,

            problem_solving INTEGER DEFAULT 0,

            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

        )
        """
    )

    # =====================================================
    # PROGRESS
    # =====================================================

    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS progress (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            student_id INTEGER NOT NULL,

            career_readiness REAL DEFAULT 0,

            project_progress REAL DEFAULT 0,

            overall_progress REAL DEFAULT 0,

            completed_projects INTEGER DEFAULT 0,

            recorded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

            FOREIGN KEY (student_id)
                REFERENCES students(id)

        )
        """
    )

    # =====================================================
    # ASSESSMENTS
    # =====================================================

    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS assessments (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            student_id INTEGER NOT NULL,

            score REAL DEFAULT 0,

            assessment_type TEXT,

            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

            FOREIGN KEY (student_id)
                REFERENCES students(id)

        )
        """
    )

    # =====================================================
    # INTERVIEWS
    # =====================================================

    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS interviews (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            student_id INTEGER NOT NULL,

            score REAL DEFAULT 0,

            interview_type TEXT,

            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

            FOREIGN KEY (student_id)
                REFERENCES students(id)

        )
        """
    )

    # =====================================================
    # SKILL GAPS
    # =====================================================

    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS skill_gaps (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            student_id INTEGER NOT NULL,

            skill_name TEXT NOT NULL,

            current_score REAL DEFAULT 0,

            required_score REAL DEFAULT 0,

            gap_score REAL DEFAULT 0,

            priority TEXT,

            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

            FOREIGN KEY (student_id)
                REFERENCES students(id)

        )
        """
    )

    # =====================================================
    # INTERNSHIPS
    # =====================================================

    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS internships (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            student_id INTEGER NOT NULL,

            project_name TEXT,

            status TEXT DEFAULT 'Not Started',

            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

            FOREIGN KEY (student_id)
                REFERENCES students(id)

        )
        """
    )

    # =====================================================
    # ROADMAPS
    # =====================================================

    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS roadmaps (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            student_id INTEGER NOT NULL,

            target_career TEXT,

            roadmap_text TEXT NOT NULL,

            ai_generated INTEGER DEFAULT 1,

            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

            FOREIGN KEY (student_id)
                REFERENCES students(id)

        )
        """
    )

    # =====================================================
    # COMMIT
    # =====================================================

    connection.commit()

    connection.close()


# =========================================================
# AUTO INITIALIZATION
# =========================================================

initialize_database()

