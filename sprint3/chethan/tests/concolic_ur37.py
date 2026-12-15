
import sqlite3

from sprint3.chethan.implementation.project_access_control import (
    is_project_member,
    check_project_membership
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

        INSERT INTO projects VALUES (1, 'Project One', 10);
        INSERT INTO projects VALUES (2, 'Project Two', 20);

        INSERT INTO project_members VALUES (1, 10);
        INSERT INTO project_members VALUES (1, 30);
        INSERT INTO project_members VALUES (2, 20);
        INSERT INTO project_members VALUES (2, 40);
    """)

    connection.commit()
    return connection


def main():
    connection = create_database()

    scenarios = [
        {
            "name": "Existing member",
            "project_id": 1,
            "user_id": 30,
            "expected": 200,
            "condition": "Project exists AND membership exists"
        },
        {
            "name": "Non-member",
            "project_id": 1,
            "user_id": 99,
            "expected": 403,
            "condition": "Project exists AND membership does not exist"
        },
        {
            "name": "Nonexistent project",
            "project_id": 99,
            "user_id": 30,
            "expected": 404,
            "condition": "Project does not exist"
        },
        {
            "name": "Member of another project",
            "project_id": 1,
            "user_id": 40,
            "expected": 403,
            "condition": "Project exists AND no matching project membership"
        },
        {
            "name": "Project creator recorded as member",
            "project_id": 1,
            "user_id": 10,
            "expected": 200,
            "condition": "Project exists AND creator has membership record"
        }
    ]

    print("UR37 CONCOLIC-STYLE EXPLORATION")
    print("=" * 55)

    for index, scenario in enumerate(scenarios, start=1):
        result, status_code = check_project_membership(
            connection,
            scenario["project_id"],
            scenario["user_id"]
        )

        passed = status_code == scenario["expected"]

        print(f"\nExecution {index}: {scenario['name']}")
        print(f"Concrete input: project_id={scenario['project_id']}, "
              f"user_id={scenario['user_id']}")
        print(f"Manually derived path condition: {scenario['condition']}")
        print(f"Actual HTTP status: {status_code}")
        print(f"Expected HTTP status: {scenario['expected']}")
        print(f"Result: {'PASS' if passed else 'FAIL'}")

    print("\nMembership helper exploration")
    print("-" * 55)

    helper_scenarios = [
        (1, 30, True, "Matching membership exists"),
        (1, 99, False, "No matching membership exists"),
        (1, 40, False, "User belongs to another project only")
    ]

    for project_id, user_id, expected, condition in helper_scenarios:
        actual = is_project_member(connection, project_id, user_id)

        print(
            f"project_id={project_id}, user_id={user_id} | "
            f"Condition: {condition} | "
            f"Expected: {expected} | Actual: {actual} | "
            f"{'PASS' if actual == expected else 'FAIL'}"
        )

    connection.close()


if __name__ == "__main__":
    main()
