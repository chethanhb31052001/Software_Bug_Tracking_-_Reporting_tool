"""Sprint 2 tests for Kalyan's assigned user stories."""

import sqlite3
import unittest

from sprint2.kalyan.implementation.duplicate_detection import (
    create_bug_without_duplicates,
    find_open_duplicate
)
from sprint2.kalyan.implementation.bug_workflow import (
    get_status_history,
    update_bug_status
)
from sprint2.kalyan.implementation.bug_assignment import assign_bug

MEMBER_ID = 1
SECOND_MEMBER_ID = 2
NON_MEMBER_ID = 3


def create_test_database():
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

        CREATE TABLE bug_status_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            bug_id INTEGER NOT NULL,
            changed_by INTEGER NOT NULL,
            old_status TEXT NOT NULL,
            new_status TEXT NOT NULL,
            changed_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
        );
    """)

    connection.executemany(
        "INSERT INTO project_members (project_id, user_id) VALUES (?, ?)",
        [(1, 1), (1, 2), (2, 1)]
    )
    connection.commit()

    return connection


def submit(connection, title, project_id=1):
    result, status_code = create_bug_without_duplicates(
        connection,
        project_id,
        MEMBER_ID,
        {"title": title, "description": "Test description."}
    )
    return result, status_code


class TestDuplicateDetection(unittest.TestCase):
    """UR23 - Prevent Duplicate Open Bug Reports."""

    def setUp(self):
        self.connection = create_test_database()
        self.bug, _ = submit(self.connection, "Login button fails")

    def tearDown(self):
        self.connection.close()

    def test_duplicate_open_title_is_rejected(self):
        result, status_code = submit(self.connection, "Login button fails")

        self.assertEqual(status_code, 409)
        self.assertEqual(result["duplicate_bug_id"], self.bug["id"])

    def test_duplicate_check_ignores_case_and_spaces(self):
        result, status_code = submit(
            self.connection, "  LOGIN BUTTON FAILS  "
        )

        self.assertEqual(status_code, 409)

    def test_resolved_bug_title_can_be_reused(self):
        self.connection.execute(
            "UPDATE bugs SET status = 'resolved' WHERE id = ?",
            (self.bug["id"],)
        )

        result, status_code = submit(self.connection, "Login button fails")

        self.assertEqual(status_code, 201)

    def test_closed_bug_title_can_be_reused(self):
        self.connection.execute(
            "UPDATE bugs SET status = 'closed' WHERE id = ?",
            (self.bug["id"],)
        )

        result, status_code = submit(self.connection, "Login button fails")

        self.assertEqual(status_code, 201)

    def test_same_title_is_allowed_in_another_project(self):
        result, status_code = submit(
            self.connection, "Login button fails", project_id=2
        )

        self.assertEqual(status_code, 201)

    def test_no_duplicate_returns_none(self):
        self.assertIsNone(
            find_open_duplicate(self.connection, 1, "A different title")
        )

    def test_blank_or_non_text_title_is_not_a_duplicate(self):
        for title in ("   ", None, 123):
            self.assertIsNone(
                find_open_duplicate(self.connection, 1, title)
            )

    def test_invalid_bug_data_is_still_rejected(self):
        result, status_code = create_bug_without_duplicates(
            self.connection, 1, MEMBER_ID, None
        )

        self.assertEqual(status_code, 400)


class TestBugStatusWorkflow(unittest.TestCase):
    """UR24 - Change a Bug's Status and UR25 - Record Status History."""

    def setUp(self):
        self.connection = create_test_database()
        self.bug, _ = submit(self.connection, "Status test bug")

    def tearDown(self):
        self.connection.close()

    def change_status(self, status, user_id=MEMBER_ID, bug_id=None):
        return update_bug_status(
            self.connection,
            1,
            bug_id or self.bug["id"],
            user_id,
            {"status": status}
        )

    # UR24 - Change a Bug's Status

    def test_member_can_change_bug_status(self):
        result, status_code = self.change_status("in_progress")

        self.assertEqual(status_code, 200)
        stored = self.connection.execute(
            "SELECT status FROM bugs WHERE id = ?", (self.bug["id"],)
        ).fetchone()
        self.assertEqual(stored["status"], "in_progress")

    def test_unsupported_status_is_rejected(self):
        for status in ("waiting", "IN_PROGRESS", "", None):
            result, status_code = self.change_status(status)
            self.assertEqual(status_code, 400, repr(status))

    def test_non_dictionary_data_is_rejected(self):
        result, status_code = update_bug_status(
            self.connection, 1, self.bug["id"], MEMBER_ID, None
        )

        self.assertEqual(status_code, 400)

    def test_missing_bug_returns_not_found(self):
        result, status_code = self.change_status("resolved", bug_id=999)

        self.assertEqual(status_code, 404)

    def test_non_member_cannot_change_status(self):
        result, status_code = self.change_status(
            "resolved", user_id=NON_MEMBER_ID
        )

        self.assertEqual(status_code, 403)

    # UR25 - Record Status History

    def test_status_change_is_recorded_in_history(self):
        self.change_status("in_progress")

        history = get_status_history(self.connection, self.bug["id"])

        self.assertEqual(len(history), 1)
        self.assertEqual(history[0]["old_status"], "new")
        self.assertEqual(history[0]["new_status"], "in_progress")
        self.assertEqual(history[0]["changed_by"], MEMBER_ID)

    def test_same_status_does_not_add_history(self):
        self.change_status("in_progress")
        result, status_code = self.change_status("in_progress")

        self.assertEqual(status_code, 200)
        self.assertFalse(result["history_recorded"])
        self.assertEqual(
            len(get_status_history(self.connection, self.bug["id"])), 1
        )

    def test_history_keeps_every_change_in_order(self):
        for status in ("in_progress", "resolved", "closed"):
            self.change_status(status)

        history = get_status_history(self.connection, self.bug["id"])

        self.assertEqual(
            [(row["old_status"], row["new_status"]) for row in history],
            [
                ("new", "in_progress"),
                ("in_progress", "resolved"),
                ("resolved", "closed")
            ]
        )


class TestBugAssignment(unittest.TestCase):
    """UR26 - Assign a Bug to a Project Member."""

    def setUp(self):
        self.connection = create_test_database()
        self.bug, _ = submit(self.connection, "Assignment test bug")

    def tearDown(self):
        self.connection.close()

    def assign(self, assignee_id, user_id=MEMBER_ID, bug_id=None):
        return assign_bug(
            self.connection,
            1,
            bug_id or self.bug["id"],
            user_id,
            {"assignee_id": assignee_id}
        )

    def test_bug_can_be_assigned_to_project_member(self):
        result, status_code = self.assign(SECOND_MEMBER_ID)

        self.assertEqual(status_code, 200)
        stored = self.connection.execute(
            "SELECT assignee_id FROM bugs WHERE id = ?", (self.bug["id"],)
        ).fetchone()
        self.assertEqual(stored["assignee_id"], SECOND_MEMBER_ID)

    def test_non_member_cannot_be_assigned(self):
        result, status_code = self.assign(NON_MEMBER_ID)

        self.assertEqual(status_code, 400)
        stored = self.connection.execute(
            "SELECT assignee_id FROM bugs WHERE id = ?", (self.bug["id"],)
        ).fetchone()
        self.assertIsNone(stored["assignee_id"])

    def test_invalid_assignee_id_types_are_rejected(self):
        for assignee_id in (True, "2", 2.5):
            result, status_code = self.assign(assignee_id)
            self.assertEqual(status_code, 400, repr(assignee_id))

    def test_non_dictionary_data_is_rejected(self):
        result, status_code = assign_bug(
            self.connection, 1, self.bug["id"], MEMBER_ID, None
        )

        self.assertEqual(status_code, 400)

    def test_missing_assignee_id_is_rejected(self):
        result, status_code = assign_bug(
            self.connection, 1, self.bug["id"], MEMBER_ID, {}
        )

        self.assertEqual(status_code, 400)

    def test_missing_bug_returns_not_found(self):
        result, status_code = self.assign(SECOND_MEMBER_ID, bug_id=999)

        self.assertEqual(status_code, 404)

    def test_non_member_cannot_assign_bug(self):
        result, status_code = self.assign(
            SECOND_MEMBER_ID, user_id=NON_MEMBER_ID
        )

        self.assertEqual(status_code, 403)


if __name__ == "__main__":
    unittest.main()
