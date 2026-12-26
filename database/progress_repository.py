from database.database import get_connection


# =========================================================
# SAVE PROGRESS
# =========================================================

def save_progress(
    student_id,
    career_readiness,
    project_progress,
    overall_progress,
    completed_projects,
):

    if not student_id:
        raise ValueError(
            "student_id is required."
        )

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute(
        """
        INSERT INTO progress (
            student_id,
            career_readiness,
            project_progress,
            overall_progress,
            completed_projects
        )
        VALUES (?, ?, ?, ?, ?)
        """,
        (
            student_id,
            float(career_readiness),
            float(project_progress),
            float(overall_progress),
            int(completed_projects),
        ),
    )

    connection.commit()

    connection.close()


# =========================================================
# GET PROGRESS HISTORY
# =========================================================

def get_progress_history(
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
            career_readiness,
            project_progress,
            overall_progress,
            completed_projects,
            recorded_at
        FROM progress
        WHERE student_id = ?
        ORDER BY recorded_at DESC, id DESC
        """,
        (
            student_id,
        ),
    )

    records = cursor.fetchall()

    connection.close()

    return [
        dict(record)
        for record in records
    ]


# =========================================================
# GET LATEST PROGRESS
# =========================================================

def get_latest_progress(
    student_id,
):

    if not student_id:
        return None

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT
            id,
            student_id,
            career_readiness,
            project_progress,
            overall_progress,
            completed_projects,
            recorded_at
        FROM progress
        WHERE student_id = ?
        ORDER BY recorded_at DESC, id DESC
        LIMIT 1
        """,
        (
            student_id,
        ),
    )

    record = cursor.fetchone()

    connection.close()

    if record is None:
        return None

    return dict(record)


# =========================================================
# CALCULATE ROADMAP PROGRESS
# =========================================================

def calculate_roadmap_progress(
    roadmap,
):
    """
    Calculate a basic roadmap completion percentage.

    A roadmap phase is considered completed when its
    completed value is True.
    """

    if not roadmap:
        return 0.0

    phases = roadmap.get(
        "phases",
        [],
    )

    if not phases:
        return 0.0

    completed = 0

    for phase in phases:

        if phase.get(
            "completed",
            False,
        ):
            completed += 1

    total = len(phases)

    return (
        completed / total
    ) * 100


# =========================================================
# SAVE ROADMAP PROGRESS
# =========================================================

def save_roadmap_progress(
    student_id,
    roadmap,
    career_readiness=0,
    completed_projects=0,
):
    """
    Save roadmap progress into the existing progress table.
    """

    if not student_id:
        raise ValueError(
            "student_id is required."
        )

    roadmap_progress = (
        calculate_roadmap_progress(
            roadmap
        )
    )

    overall_progress = (
        (
            float(career_readiness)
            + float(roadmap_progress)
        )
        / 2
    )

    save_progress(
        student_id=student_id,
        career_readiness=career_readiness,
        project_progress=roadmap_progress,
        overall_progress=overall_progress,
        completed_projects=completed_projects,
    )