import sqlite3
from pathlib import Path
from typing import Optional


# =========================================================
# DATABASE LOCATION
# =========================================================

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
DATABASE_PATH = DATA_DIR / "skillbridge.db"


# =========================================================
# DATABASE CONNECTION
# =========================================================

def get_connection():
    """
    Create and return a connection to the SkillBridge database.
    """
    DATA_DIR.mkdir(exist_ok=True)

    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row

    return connection


# =========================================================
# SAVE CERTIFICATE
# =========================================================

def save_certificate(
    student_id: int,
    internship_title: str,
    certificate_id: str,
    certificate_path: str,
) -> int:
    """
    Save a generated certificate record.

    Returns:
        int: ID of the newly created certificate record.
    """

    if not student_id:
        raise ValueError("student_id is required.")

    if not internship_title:
        raise ValueError("internship_title is required.")

    if not certificate_id:
        raise ValueError("certificate_id is required.")

    if not certificate_path:
        raise ValueError("certificate_path is required.")

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute(
            """
            INSERT INTO certificates (
                student_id,
                internship_title,
                certificate_id,
                certificate_path
            )
            VALUES (?, ?, ?, ?)
            """,
            (
                student_id,
                internship_title,
                certificate_id,
                certificate_path,
            ),
        )

        connection.commit()

        return cursor.lastrowid

    finally:
        connection.close()


# =========================================================
# GET CERTIFICATE BY ID
# =========================================================

def get_certificate(certificate_id: str) -> Optional[dict]:
    """
    Retrieve a certificate using its certificate ID.

    Returns:
        dict if found, otherwise None.
    """

    if not certificate_id:
        return None

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute(
            """
            SELECT *
            FROM certificates
            WHERE certificate_id = ?
            """,
            (certificate_id,),
        )

        row = cursor.fetchone()

        if row is None:
            return None

        return dict(row)

    finally:
        connection.close()


# =========================================================
# GET STUDENT CERTIFICATES
# =========================================================

def get_student_certificates(student_id: int) -> list:
    """
    Retrieve all certificates belonging to a student.

    Returns:
        list of certificate dictionaries.
    """

    if not student_id:
        return []

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute(
            """
            SELECT *
            FROM certificates
            WHERE student_id = ?
            ORDER BY created_at DESC
            """,
            (student_id,),
        )

        rows = cursor.fetchall()

        return [dict(row) for row in rows]

    finally:
        connection.close()


# =========================================================
# CHECK EXISTING CERTIFICATE
# =========================================================

def certificate_exists(certificate_id: str) -> bool:
    """
    Check whether a certificate already exists.
    """

    if not certificate_id:
        return False

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute(
            """
            SELECT 1
            FROM certificates
            WHERE certificate_id = ?
            LIMIT 1
            """,
            (certificate_id,),
        )

        return cursor.fetchone() is not None

    finally:
        connection.close()