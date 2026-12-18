
import sqlite3

from sprint3.chethan.implementation.project_member_management import (
    remove_project_member
)


def create_database():
    connection = sqlite3.connect(":memory:")
    connection.row_factory = sqlite3.Row

    connection.executescript("""
        CREATE TABLE projects (
            id INTEGER PRIMARY KEY,
            name TEXT,
            created_by INTEGER
        );

        CREATE TABLE project_members (
            project_id INTEGER,
            user_id INTEGER,
            PRIMARY KEY (project_id, user_id)
        );

        CREATE TABLE bugs (
            id INTEGER PRIMARY KEY,
            project_id INTEGER,
            assignee_id INTEGER,
            status TEXT
        );
    """)

    connection.execute(
        "INSERT INTO projects VALUES (1, 'Project One', 10)"
    )

    connection.executemany(
        "INSERT INTO project_members VALUES (?, ?)",
        [(1, 10), (1, 20), (1, 30), (1, 40), (1, 50)]
    )

    connection.executemany(
        "INSERT INTO bugs VALUES (?, ?, ?, ?)",
        [
            (1, 1, 40, "new"),
            (2, 1, 50, "resolved"),
            (3, 1, 60, "closed")
        ]
    )

    connection.commit()
    return connection


def run_case(connection, number, project_id, requester_id, user_id):
    result, http_status = remove_project_member(
        connection, project_id, requester_id, user_id
    )

    print(f"\nExecution {number}")
    print(
        f"Concrete inputs: project_id={project_id}, "
        f"requester_id={requester_id}, user_id={user_id}"
    )

    if project_id != 1:
        path = "Project does not exist"
    elif requester_id != 10:
        path = "Requester is not project creator"
    elif user_id == 10:
        path = "Creator self-removal rejected"
    elif user_id not in (10, 20, 30, 40, 50):
        path = "Target is not a project member"
    elif user_id == 40:
        path = "Target has an open assigned bug"
    else:
        path = "Eligible member removal"

    print(f"Explored path: {path}")
    print(f"HTTP status: {http_status}")
    print(f"Response: {result}")


def explore():
    connection = create_database()

    print("UR13 CONCOLIC EXPLORATION")
    print("=" * 55)

    test_inputs = [
        (99, 10, 20),
        (1, 20, 30),
        (1, 10, 10),
        (1, 10, 99),
        (1, 10, 40),
        (1, 10, 20),
        (1, 10, 50)
    ]

    for number, inputs in enumerate(test_inputs, start=1):
        run_case(connection, number, *inputs)

    connection.close()


if __name__ == "__main__":
    explore()
