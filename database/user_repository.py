from database.database import get_connection


# =========================================================
# CREATE STUDENT
# =========================================================

def create_student(profile):

    if not profile:
        raise ValueError("Profile cannot be empty.")

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        """
        INSERT INTO students (
            name,
            class_level,
            school,
            target_career,
            experience_level,
            python,
            sql,
            machine_learning,
            data_analysis,
            communication,
            problem_solving
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (
            profile.get("name", ""),
            profile.get("class_level", ""),
            profile.get("school", ""),
            profile.get("target_career", ""),
            profile.get("experience_level", ""),
            int(profile.get("python", 0)),
            int(profile.get("sql", 0)),
            int(profile.get("machine_learning", 0)),
            int(profile.get("data_analysis", 0)),
            int(profile.get("communication", 0)),
            int(profile.get("problem_solving", 0)),
        ),
    )

    student_id = cursor.lastrowid

    connection.commit()
    connection.close()

    return student_id


# =========================================================
# GET STUDENT
# =========================================================

def get_student(student_id):

    if student_id is None:
        return None

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT *
        FROM students
        WHERE id = ?
        """,
        (int(student_id),),
    )

    row = cursor.fetchone()

    connection.close()

    if row is None:
        return None

    return dict(row)


# =========================================================
# UPDATE STUDENT
# =========================================================

def update_student(
    student_id,
    profile,
):

    if student_id is None:
        raise ValueError("student_id is required.")

    if not profile:
        raise ValueError("Profile cannot be empty.")

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        """
        UPDATE students
        SET
            name = ?,
            class_level = ?,
            school = ?,
            target_career = ?,
            experience_level = ?,
            python = ?,
            sql = ?,
            machine_learning = ?,
            data_analysis = ?,
            communication = ?,
            problem_solving = ?
        WHERE id = ?
        """,
        (
            profile.get("name", ""),
            profile.get("class_level", ""),
            profile.get("school", ""),
            profile.get("target_career", ""),
            profile.get("experience_level", ""),
            int(profile.get("python", 0)),
            int(profile.get("sql", 0)),
            int(profile.get("machine_learning", 0)),
            int(profile.get("data_analysis", 0)),
            int(profile.get("communication", 0)),
            int(profile.get("problem_solving", 0)),
            int(student_id),
        ),
    )

    connection.commit()
    connection.close()

    return True


# =========================================================
# GET LATEST STUDENT
# =========================================================

def get_latest_student():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT *
        FROM students
        ORDER BY id DESC
        LIMIT 1
        """
    )

    row = cursor.fetchone()

    connection.close()

    if row is None:
        return None

    return dict(row)


# =========================================================
# DELETE STUDENT
# =========================================================

def delete_student(student_id):

    if student_id is None:
        return False

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        """
        DELETE FROM students
        WHERE id = ?
        """,
        (int(student_id),),
    )

    deleted = cursor.rowcount > 0

    connection.commit()
    connection.close()

    return deleted

