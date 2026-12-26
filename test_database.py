from database.database import get_connection


connection = get_connection()

cursor = connection.cursor()


# Check whether a student exists
cursor.execute(
    "SELECT id, name FROM students"
)

students = cursor.fetchall()


print("Students:")
print("---------")


for student in students:

    print(
        f"ID: {student['id']} | "
        f"Name: {student['name']}"
    )


# Insert a test progress record
if students:

    student_id = students[0]["id"]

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
            50.0,
            33.3,
            45.0,
            1,
        ),
    )

    connection.commit()

    print("")
    print("TEST PROGRESS RECORD INSERTED")


# Read progress records
cursor.execute(
    "SELECT * FROM progress ORDER BY id DESC"
)

records = cursor.fetchall()


print("")
print("Progress records:")
print("-----------------")


for record in records:

    print(
        f"ID: {record['id']}"
    )

    print(
        f"Student ID: {record['student_id']}"
    )

    print(
        f"Career Readiness: "
        f"{record['career_readiness']}"
    )

    print(
        f"Project Progress: "
        f"{record['project_progress']}"
    )

    print(
        f"Overall Progress: "
        f"{record['overall_progress']}"
    )

    print(
        f"Completed Projects: "
        f"{record['completed_projects']}"
    )


connection.close()