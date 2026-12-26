from database.database import get_connection


# =========================================================
# SAVE ROADMAP
# =========================================================

def save_roadmap(
    student_id,
    target_career,
    roadmap_text,
    ai_generated=True,
):
    """
    Save a roadmap for a student.
    """

    if not student_id:
        raise ValueError(
            "student_id is required."
        )

    if not roadmap_text:
        raise ValueError(
            "roadmap_text cannot be empty."
        )

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute(
        """
        INSERT INTO roadmaps (
            student_id,
            target_career,
            roadmap_text,
            ai_generated
        )

        VALUES (?, ?, ?, ?)
        """,
        (
            student_id,
            target_career,
            roadmap_text,
            1 if ai_generated else 0,
        ),
    )

    roadmap_id = cursor.lastrowid

    connection.commit()

    connection.close()

    return roadmap_id


# =========================================================
# GET LATEST ROADMAP
# =========================================================

def get_latest_roadmap(student_id):
    """
    Return the most recently saved roadmap.
    """

    if not student_id:
        return None

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT *
        FROM roadmaps
        WHERE student_id = ?
        ORDER BY id DESC
        LIMIT 1
        """,
        (student_id,),
    )

    row = cursor.fetchone()

    connection.close()

    if row is None:
        return None

    return dict(row)


# =========================================================
# GET ALL ROADMAPS
# =========================================================

def get_student_roadmaps(student_id):
    """
    Return all roadmaps belonging to a student.
    """

    if not student_id:
        return []

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT *
        FROM roadmaps
        WHERE student_id = ?
        ORDER BY id DESC
        """,
        (student_id,),
    )

    rows = cursor.fetchall()

    connection.close()

    return [
        dict(row)
        for row in rows
    ]


# =========================================================
# UPDATE ROADMAP
# =========================================================

def update_roadmap(
    roadmap_id,
    roadmap_text,
):
    """
    Update an existing roadmap.
    """

    if not roadmap_id:
        raise ValueError(
            "roadmap_id is required."
        )

    if not roadmap_text:
        raise ValueError(
            "roadmap_text cannot be empty."
        )

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute(
        """
        UPDATE roadmaps

        SET
            roadmap_text = ?,
            updated_at = CURRENT_TIMESTAMP

        WHERE id = ?
        """,
        (
            roadmap_text,
            roadmap_id,
        ),
    )

    connection.commit()

    connection.close()


# =========================================================
# DELETE ROADMAP
# =========================================================

def delete_roadmap(roadmap_id):
    """
    Delete a roadmap by ID.
    """

    if not roadmap_id:
        raise ValueError(
            "roadmap_id is required."
        )

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute(
        """
        DELETE FROM roadmaps
        WHERE id = ?
        """,
        (roadmap_id,),
    )

    connection.commit()

    connection.close()