
import sqlite3

from sprint3.chethan.implementation.bug_status_filter import (
    filter_bugs_by_status,
    VALID_BUG_STATUSES
)


def create_database():
    connection = sqlite3.connect(":memory:")
    connection.row_factory = sqlite3.Row

    connection.execute("""
        CREATE TABLE bugs (
            id INTEGER PRIMARY KEY,
            project_id INTEGER,
            title TEXT,
            description TEXT,
            severity TEXT,
            priority TEXT,
            status TEXT,
            reporter_id INTEGER,
            assignee_id INTEGER,
            created_at TEXT,
            updated_at TEXT
        )
    """)

    connection.execute("""
        INSERT INTO bugs (
            id, project_id, title, description, severity,
            priority, status, reporter_id, assignee_id,
            created_at, updated_at
        )
        VALUES (1, 1, 'Test Bug', 'Test Description',
                'high', 'urgent', 'new', 1, 2,
                '2026-12-15', '2026-12-15')
    """)

    connection.commit()
    return connection


def explore():
    connection = create_database()

    test_inputs = [
        {"project_id": 1, "status": "new"},
        {"project_id": 1, "status": "invalid"},
        {"project_id": 1, "status": "closed"}
    ]

    print("UR32 CONCOLIC EXPLORATION")
    print("=" * 50)

    for index, test_input in enumerate(test_inputs, start=1):
        project_id = test_input["project_id"]
        status = test_input["status"]

        branch_taken = status not in VALID_BUG_STATUSES

        result, http_status = filter_bugs_by_status(
            connection, project_id, status
        )

        print(f"\nExecution {index}")
        print(f"Concrete input: project_id={project_id}, status={status}")
        print(f"Path condition: status not in VALID_BUG_STATUSES = {branch_taken}")
        print(f"Branch: {'INVALID STATUS' if branch_taken else 'VALID STATUS'}")
        print(f"HTTP status: {http_status}")

        if http_status == 200:
            print(f"Returned bugs: {len(result['bugs'])}")
        else:
            print(f"Returned error: {result['error']}")

    connection.close()


if __name__ == "__main__":
    explore()
