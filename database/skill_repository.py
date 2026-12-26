from database.database import get_connection


# =========================================================
# SAVE ONE SKILL GAP
# =========================================================

def save_skill_gap(
    student_id,
    skill_name,
    current_score,
    required_score,
    gap_score,
    priority,
):

    if not student_id:
        raise ValueError(
            "student_id is required."
        )

    if not skill_name:
        raise ValueError(
            "skill_name is required."
        )

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute(
        """
        INSERT INTO skill_gaps (
            student_id,
            skill_name,
            current_score,
            required_score,
            gap_score,
            priority
        )
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        (
            int(student_id),
            str(skill_name),
            float(current_score),
            float(required_score),
            float(gap_score),
            str(priority),
        ),
    )

    connection.commit()

    connection.close()

    return cursor.lastrowid


# =========================================================
# SAVE MULTIPLE SKILL GAPS
# =========================================================

def save_skill_gaps(
    student_id,
    skill_results,
):

    if not student_id:
        raise ValueError(
            "student_id is required."
        )

    if not skill_results:
        return 0


    connection = get_connection()

    cursor = connection.cursor()

    saved_count = 0


    try:

        for result in skill_results:

            if not isinstance(
                result,
                dict,
            ):

                continue


            cursor.execute(
                """
                INSERT INTO skill_gaps (
                    student_id,
                    skill_name,
                    current_score,
                    required_score,
                    gap_score,
                    priority
                )
                VALUES (?, ?, ?, ?, ?, ?)
                """,
                (
                    int(student_id),

                    str(
                        result.get(
                            "skill",
                            "Unknown",
                        )
                    ),

                    float(
                        result.get(
                            "current",
                            0,
                        )
                    ),

                    float(
                        result.get(
                            "required",
                            0,
                        )
                    ),

                    float(
                        result.get(
                            "gap",
                            0,
                        )
                    ),

                    str(
                        result.get(
                            "priority",
                            "Low",
                        )
                    ),
                ),
            )

            saved_count += 1


        connection.commit()

        return saved_count


    except Exception:

        connection.rollback()

        raise


    finally:

        connection.close()


# =========================================================
# REPLACE CURRENT SKILL GAP ANALYSIS
# =========================================================

def replace_skill_gaps(
    student_id,
    skill_results,
):

    if not student_id:
        raise ValueError(
            "student_id is required."
        )


    # Remove the previous analysis first.

    delete_skill_gaps(
        student_id
    )


    # Save the new analysis.

    return save_skill_gaps(
        student_id,
        skill_results,
    )


# =========================================================
# GET ALL SKILL GAPS
# =========================================================

def get_skill_gaps(
    student_id,
):

    if not student_id:
        return []


    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT
            id,
            student_id,
            skill_name,
            current_score,
            required_score,
            gap_score,
            priority,
            created_at
        FROM skill_gaps
        WHERE student_id = ?
        ORDER BY gap_score DESC, id DESC
        """,
        (
            int(student_id),
        ),
    )

    records = cursor.fetchall()

    connection.close()

    return [
        dict(record)
        for record in records
    ]


# =========================================================
# GET LATEST SKILL GAPS
# =========================================================

def get_latest_skill_gaps(
    student_id,
):

    if not student_id:
        return []


    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT
            id,
            student_id,
            skill_name,
            current_score,
            required_score,
            gap_score,
            priority,
            created_at
        FROM skill_gaps
        WHERE student_id = ?
        ORDER BY id DESC
        """,
        (
            int(student_id),
        ),
    )

    records = cursor.fetchall()

    connection.close()

    return [
        dict(record)
        for record in records
    ]


# =========================================================
# GET HIGHEST PRIORITY GAPS
# =========================================================

def get_high_priority_gaps(
    student_id,
):

    if not student_id:
        return []


    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT
            id,
            student_id,
            skill_name,
            current_score,
            required_score,
            gap_score,
            priority,
            created_at
        FROM skill_gaps
        WHERE student_id = ?
        AND priority = 'High'
        ORDER BY gap_score DESC, id DESC
        """,
        (
            int(student_id),
        ),
    )

    records = cursor.fetchall()

    connection.close()

    return [
        dict(record)
        for record in records
    ]


# =========================================================
# DELETE STUDENT SKILL GAPS
# =========================================================

def delete_skill_gaps(
    student_id,
):

    if not student_id:
        return


    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute(
        """
        DELETE FROM skill_gaps
        WHERE student_id = ?
        """,
        (
            int(student_id),
        ),
    )

    connection.commit()

    connection.close()

