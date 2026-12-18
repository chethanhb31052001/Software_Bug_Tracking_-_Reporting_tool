"""Shared in-memory test database for Kalyan's Sprint 3 tests."""

import sqlite3

MEMBER_ID = 1
SECOND_MEMBER_ID = 2
NON_MEMBER_ID = 3
PROJECT_ID = 1
OTHER_PROJECT_ID = 2


def create_test_database():
    """
    Create the tables used by UR27-UR30 with the same columns as the
    shared application.

    Project 1 members: users 1 and 2. Project 2 member: user 3.
    Bugs: 1 (project 1, assigned to user 2), 2 (project 1, assigned to
    user 1), 3 (project 1, not assigned), 4 (project 2, assigned to user 3).
    """

    connection = sqlite3.connect(":memory:")
    connection.row_factory = sqlite3.Row

    connection.executescript("""
        CREATE TABLE project_members (
            project_id INTEGER NOT NULL,
            user_id INTEGER NOT NULL,
            PRIMARY KEY (project_id, user_id)
        );

        CREATE TABLE bugs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            project_id INTEGER NOT NULL,
            reporter_id INTEGER NOT NULL,
            assignee_id INTEGER,
            title TEXT NOT NULL,
            description TEXT NOT NULL,
            reproduction_steps TEXT NOT NULL DEFAULT '',
            expected_result TEXT NOT NULL DEFAULT '',
            actual_result TEXT NOT NULL DEFAULT '',
            environment TEXT NOT NULL DEFAULT '',
            severity TEXT NOT NULL DEFAULT 'medium',
            priority TEXT NOT NULL DEFAULT 'normal',
            status TEXT NOT NULL DEFAULT 'new',
            resolution TEXT NOT NULL DEFAULT '',
            created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
            updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
        );

        CREATE TABLE bug_comments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            bug_id INTEGER NOT NULL,
            user_id INTEGER NOT NULL,
            comment_text TEXT NOT NULL,
            created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
        );
    """)

    connection.executemany(
        "INSERT INTO project_members (project_id, user_id) VALUES (?, ?)",
        [(1, 1), (1, 2), (2, 3)]
    )
    connection.executemany(
        """
        INSERT INTO bugs (id, project_id, reporter_id, assignee_id,
                          title, description)
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        [
            (1, 1, 1, 2, "Login fails", "Login button does nothing."),
            (2, 1, 1, 1, "Logout fails", "Logout keeps the session."),
            (3, 1, 2, None, "Typo on home page", "Heading is misspelt."),
            (4, 2, 3, 3, "Payment error", "Card is declined."),
        ]
    )
    connection.commit()

    return connection
