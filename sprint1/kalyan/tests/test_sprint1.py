"""Sprint 1 tests for Kalyan's assigned user stories."""

import sqlite3
import unittest

from sprint1.kalyan.implementation.bug_reporting import (
    SEVERITIES,
    create_bug
)
from sprint1.kalyan.implementation.bug_viewing import (
    get_bug,
    list_project_bugs
)
from sprint1.kalyan.implementation.bug_editing import edit_bug

MEMBER_ID = 1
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
    """)

    connection.executemany(
        "INSERT INTO project_members (project_id, user_id) VALUES (?, ?)",
        [(1, 1), (1, 2), (2, 1)]
    )
    connection.commit()

    return connection


def valid_bug(title="Login button fails"):
    return {
        "title": title,
        "description": "Clicking the login button does nothing."
    }


class TestBugReporting(unittest.TestCase):
    """UR14 - Submit a Bug Report."""

    def setUp(self):
        self.connection = create_test_database()

    def tearDown(self):
        self.connection.close()

    def test_member_can_submit_bug_report(self):
        result, status_code = create_bug(
            self.connection, 1, MEMBER_ID, valid_bug()
        )

        self.assertEqual(status_code, 201)
        self.assertEqual(result["title"], "Login button fails")
        self.assertEqual(result["reporter_id"], MEMBER_ID)
        self.assertEqual(result["status"], "new")

    def test_full_bug_report_details_are_stored(self):
        result, status_code = create_bug(
            self.connection,
            1,
            MEMBER_ID,
            {
                "title": "  Checkout crash  ",
                "description": "  The app closes at checkout.  ",
                "reproduction_steps": "1. Add item 2. Press Pay",
                "expected_result": "Payment page opens",
                "actual_result": "Application closes",
                "environment": "Chrome 120 on Windows 11",
                "severity": "high",
                "priority": "urgent"
            }
        )

        self.assertEqual(status_code, 201)

        stored = self.connection.execute(
            "SELECT * FROM bugs WHERE id = ?",
            (result["id"],)
        ).fetchone()

        self.assertEqual(stored["title"], "Checkout crash")
        self.assertEqual(stored["description"], "The app closes at checkout.")
        self.assertEqual(stored["reproduction_steps"], "1. Add item 2. Press Pay")
        self.assertEqual(stored["environment"], "Chrome 120 on Windows 11")
        self.assertEqual(stored["severity"], "high")
        self.assertEqual(stored["priority"], "urgent")

    def test_blank_title_or_description_is_rejected(self):
        for data in (
            {"title": "   ", "description": "Description"},
            {"title": "Title", "description": "   "}
        ):
            result, status_code = create_bug(
                self.connection, 1, MEMBER_ID, data
            )
            self.assertEqual(status_code, 400)

    def test_non_text_title_is_rejected(self):
        result, status_code = create_bug(
            self.connection,
            1,
            MEMBER_ID,
            {"title": 123, "description": "Description"}
        )

        self.assertEqual(status_code, 400)

    def test_non_dictionary_data_is_rejected(self):
        result, status_code = create_bug(
            self.connection, 1, MEMBER_ID, None
        )

        self.assertEqual(status_code, 400)

    def test_non_text_optional_fields_are_rejected(self):
        for bad_value in ([1, 2], {"step": 1}, None, 5):
            data = valid_bug()
            data["reproduction_steps"] = bad_value

            result, status_code = create_bug(
                self.connection, 1, MEMBER_ID, data
            )
            self.assertEqual(status_code, 400, repr(bad_value))

        count = self.connection.execute(
            "SELECT COUNT(*) FROM bugs"
        ).fetchone()[0]
        self.assertEqual(count, 0)

    def test_unsupported_priority_is_rejected(self):
        data = valid_bug()
        data["priority"] = "immediate"

        result, status_code = create_bug(
            self.connection, 1, MEMBER_ID, data
        )

        self.assertEqual(status_code, 400)

    def test_non_member_cannot_submit_bug_report(self):
        result, status_code = create_bug(
            self.connection, 1, NON_MEMBER_ID, valid_bug()
        )

        self.assertEqual(status_code, 403)


class TestBugSeverity(unittest.TestCase):
    """UR18 - Set Bug Severity."""

    def setUp(self):
        self.connection = create_test_database()

    def tearDown(self):
        self.connection.close()

    def test_every_supported_severity_is_accepted(self):
        for severity in SEVERITIES:
            data = valid_bug("Severity " + severity)
            data["severity"] = severity

            result, status_code = create_bug(
                self.connection, 1, MEMBER_ID, data
            )
            self.assertEqual(status_code, 201, severity)
            self.assertEqual(result["severity"], severity)

    def test_severity_defaults_to_medium(self):
        result, status_code = create_bug(
            self.connection, 1, MEMBER_ID, valid_bug()
        )

        self.assertEqual(status_code, 201)
        self.assertEqual(result["severity"], "medium")

    def test_unsupported_severity_is_rejected(self):
        for severity in ("extreme", "HIGH", "", 3):
            data = valid_bug()
            data["severity"] = severity

            result, status_code = create_bug(
                self.connection, 1, MEMBER_ID, data
            )
            self.assertEqual(status_code, 400, repr(severity))

    def test_severity_can_be_changed_to_supported_value(self):
        bug, _ = create_bug(self.connection, 1, MEMBER_ID, valid_bug())

        result, status_code = edit_bug(
            self.connection, 1, bug["id"], MEMBER_ID, {"severity": "critical"}
        )

        self.assertEqual(status_code, 200)
        stored = self.connection.execute(
            "SELECT severity FROM bugs WHERE id = ?", (bug["id"],)
        ).fetchone()
        self.assertEqual(stored["severity"], "critical")

    def test_severity_cannot_be_changed_to_unsupported_value(self):
        bug, _ = create_bug(self.connection, 1, MEMBER_ID, valid_bug())

        result, status_code = edit_bug(
            self.connection, 1, bug["id"], MEMBER_ID, {"severity": "blocker"}
        )

        self.assertEqual(status_code, 400)


class TestBugViewing(unittest.TestCase):
    """UR20 - View Project Bugs and UR21 - View a Bug Report."""

    def setUp(self):
        self.connection = create_test_database()
        self.first_bug, _ = create_bug(
            self.connection, 1, MEMBER_ID, valid_bug("First bug")
        )
        self.second_bug, _ = create_bug(
            self.connection, 1, MEMBER_ID, valid_bug("Second bug")
        )
        self.other_project_bug, _ = create_bug(
            self.connection, 2, MEMBER_ID, valid_bug("Other project bug")
        )

    def tearDown(self):
        self.connection.close()

    # UR20 - View Project Bugs

    def test_member_can_list_project_bugs(self):
        result, status_code = list_project_bugs(
            self.connection, 1, MEMBER_ID
        )

        self.assertEqual(status_code, 200)
        self.assertEqual(
            [bug["title"] for bug in result["bugs"]],
            ["First bug", "Second bug"]
        )

    def test_bug_list_excludes_other_projects(self):
        result, status_code = list_project_bugs(
            self.connection, 1, MEMBER_ID
        )

        self.assertNotIn(
            self.other_project_bug["id"],
            [bug["id"] for bug in result["bugs"]]
        )

    def test_project_without_bugs_returns_empty_list(self):
        self.connection.execute(
            "INSERT INTO project_members (project_id, user_id) VALUES (3, 1)"
        )

        result, status_code = list_project_bugs(
            self.connection, 3, MEMBER_ID
        )

        self.assertEqual(status_code, 200)
        self.assertEqual(result["bugs"], [])

    def test_non_member_cannot_list_project_bugs(self):
        result, status_code = list_project_bugs(
            self.connection, 1, NON_MEMBER_ID
        )

        self.assertEqual(status_code, 403)

    # UR21 - View a Bug Report

    def test_member_can_view_bug_details(self):
        result, status_code = get_bug(
            self.connection, 1, self.first_bug["id"], MEMBER_ID
        )

        self.assertEqual(status_code, 200)
        self.assertEqual(result["title"], "First bug")
        self.assertIn("reproduction_steps", result)
        self.assertIn("environment", result)

    def test_missing_bug_returns_not_found(self):
        result, status_code = get_bug(self.connection, 1, 999, MEMBER_ID)

        self.assertEqual(status_code, 404)

    def test_bug_from_another_project_returns_not_found(self):
        result, status_code = get_bug(
            self.connection, 1, self.other_project_bug["id"], MEMBER_ID
        )

        self.assertEqual(status_code, 404)

    def test_non_member_cannot_view_bug_details(self):
        result, status_code = get_bug(
            self.connection, 1, self.first_bug["id"], NON_MEMBER_ID
        )

        self.assertEqual(status_code, 403)


class TestBugEditing(unittest.TestCase):
    """UR22 - Edit a Bug Report."""

    def setUp(self):
        self.connection = create_test_database()
        self.bug, _ = create_bug(
            self.connection, 1, MEMBER_ID, valid_bug()
        )

    def tearDown(self):
        self.connection.close()

    def test_member_can_edit_bug_details(self):
        result, status_code = edit_bug(
            self.connection,
            1,
            self.bug["id"],
            MEMBER_ID,
            {"environment": "  Firefox 121  ", "priority": "high"}
        )

        self.assertEqual(status_code, 200)

        stored = self.connection.execute(
            "SELECT environment, priority FROM bugs WHERE id = ?",
            (self.bug["id"],)
        ).fetchone()
        self.assertEqual(stored["environment"], "Firefox 121")
        self.assertEqual(stored["priority"], "high")

    def test_blank_title_is_rejected(self):
        result, status_code = edit_bug(
            self.connection, 1, self.bug["id"], MEMBER_ID, {"title": "   "}
        )

        self.assertEqual(status_code, 400)

    def test_unsupported_fields_only_are_rejected(self):
        result, status_code = edit_bug(
            self.connection,
            1,
            self.bug["id"],
            MEMBER_ID,
            {"status": "closed", "unknown": "value"}
        )

        self.assertEqual(status_code, 400)

    def test_non_text_value_is_rejected(self):
        result, status_code = edit_bug(
            self.connection, 1, self.bug["id"], MEMBER_ID, {"environment": 4}
        )

        self.assertEqual(status_code, 400)

    def test_blank_description_is_rejected(self):
        result, status_code = edit_bug(
            self.connection,
            1,
            self.bug["id"],
            MEMBER_ID,
            {"description": "   "}
        )

        self.assertEqual(status_code, 400)

    def test_non_dictionary_data_is_rejected(self):
        result, status_code = edit_bug(
            self.connection, 1, self.bug["id"], MEMBER_ID, None
        )

        self.assertEqual(status_code, 400)

    def test_invalid_priority_is_rejected(self):
        result, status_code = edit_bug(
            self.connection,
            1,
            self.bug["id"],
            MEMBER_ID,
            {"priority": "immediate"}
        )

        self.assertEqual(status_code, 400)

    def test_missing_bug_returns_not_found(self):
        result, status_code = edit_bug(
            self.connection, 1, 999, MEMBER_ID, {"environment": "Test"}
        )

        self.assertEqual(status_code, 404)

    def test_non_member_cannot_edit_bug(self):
        result, status_code = edit_bug(
            self.connection,
            1,
            self.bug["id"],
            NON_MEMBER_ID,
            {"environment": "Test"}
        )

        self.assertEqual(status_code, 403)


if __name__ == "__main__":
    unittest.main()
