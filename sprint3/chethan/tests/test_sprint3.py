
import sqlite3
import unittest

from sprint3.chethan.implementation.project_member_management import (
    remove_project_member
)
from sprint3.chethan.implementation.bug_status_filter import (
    filter_bugs_by_status
)
from sprint3.chethan.implementation.project_access_control import (
    is_project_member,
    check_project_membership
)


class TestProjectMemberManagement(unittest.TestCase):

    def setUp(self):
        self.connection = sqlite3.connect(":memory:")
        self.connection.row_factory = sqlite3.Row

        self.connection.executescript("""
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

            INSERT INTO projects (id, name, created_by)
            VALUES (1, 'Test Project', 1);

            INSERT INTO project_members (project_id, user_id)
            VALUES (1, 1), (1, 2), (1, 3);
        """)
        self.connection.commit()

    def tearDown(self):
        self.connection.close()

    def test_creator_can_remove_eligible_member(self):
        result, status = remove_project_member(self.connection, 1, 1, 2)
        self.assertEqual(status, 200)
        self.assertEqual(result["message"], "Project member removed.")

        member = self.connection.execute(
            "SELECT 1 FROM project_members WHERE project_id = 1 AND user_id = 2"
        ).fetchone()
        self.assertIsNone(member)

    def test_non_creator_cannot_remove_member(self):
        result, status = remove_project_member(self.connection, 1, 2, 3)
        self.assertEqual(status, 403)

        member = self.connection.execute(
            "SELECT 1 FROM project_members WHERE project_id = 1 AND user_id = 3"
        ).fetchone()
        self.assertIsNotNone(member)

    def test_creator_cannot_remove_themselves(self):
        result, status = remove_project_member(self.connection, 1, 1, 1)
        self.assertEqual(status, 400)

    def test_non_member_cannot_be_removed(self):
        result, status = remove_project_member(self.connection, 1, 1, 99)
        self.assertEqual(status, 404)

    def test_member_with_open_assigned_bug_cannot_be_removed(self):
        self.connection.execute(
            "INSERT INTO bugs (id, project_id, assignee_id, status) VALUES (1, 1, 2, 'in_progress')"
        )
        self.connection.commit()

        result, status = remove_project_member(self.connection, 1, 1, 2)
        self.assertEqual(status, 409)
        self.assertEqual(result["open_assigned_bugs"], 1)

        member = self.connection.execute(
            "SELECT 1 FROM project_members WHERE project_id = 1 AND user_id = 2"
        ).fetchone()
        self.assertIsNotNone(member)

    def test_member_with_only_resolved_bugs_can_be_removed(self):
        self.connection.execute(
            "INSERT INTO bugs (id, project_id, assignee_id, status) VALUES (1, 1, 2, 'resolved')"
        )
        self.connection.commit()

        result, status = remove_project_member(self.connection, 1, 1, 2)
        self.assertEqual(status, 200)

    def test_nonexistent_project_cannot_have_member_removed(self):
        result, status = remove_project_member(self.connection, 999, 1, 2)
        self.assertEqual(status, 404)


class TestBugStatusFilter(unittest.TestCase):

    def setUp(self):
        self.connection = sqlite3.connect(":memory:")
        self.connection.row_factory = sqlite3.Row

        self.connection.execute("""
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

        self.connection.executemany(
            """
            INSERT INTO bugs (
                id, project_id, title, description, severity,
                priority, status, reporter_id, assignee_id,
                created_at, updated_at
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            [
                (1, 1, "Login failure", "Login issue", "high",
                 "urgent", "new", 1, 2, "2026-12-01", "2026-12-01"),
                (2, 1, "Dashboard error", "Dashboard issue", "medium",
                 "normal", "in_progress", 1, 2, "2026-12-02", "2026-12-02"),
                (3, 1, "Profile issue", "Profile issue", "low",
                 "low", "resolved", 1, 2, "2026-12-03", "2026-12-03"),
                (4, 2, "Other project bug", "Separate project", "high",
                 "high", "new", 3, 4, "2026-12-04", "2026-12-04")
            ]
        )
        self.connection.commit()

    def tearDown(self):
        self.connection.close()

    def test_valid_status_returns_matching_bugs(self):
        result, status = filter_bugs_by_status(self.connection, 1, "new")
        self.assertEqual(status, 200)
        self.assertEqual(len(result["bugs"]), 1)
        self.assertEqual(result["bugs"][0]["title"], "Login failure")

    def test_filter_returns_only_selected_status(self):
        result, status = filter_bugs_by_status(self.connection, 1, "in_progress")
        self.assertEqual(status, 200)
        self.assertTrue(
            all(bug["status"] == "in_progress" for bug in result["bugs"])
        )

    def test_invalid_status_is_rejected(self):
        result, status = filter_bugs_by_status(self.connection, 1, "unknown")
        self.assertEqual(status, 400)
        self.assertIn("error", result)

    def test_valid_status_with_no_matching_bugs_returns_empty_list(self):
        result, status = filter_bugs_by_status(self.connection, 1, "closed")
        self.assertEqual(status, 200)
        self.assertEqual(result["bugs"], [])

    def test_filter_returns_only_bugs_from_selected_project(self):
        result, status = filter_bugs_by_status(self.connection, 1, "new")
        self.assertEqual(status, 200)
        self.assertTrue(all(bug["id"] != 4 for bug in result["bugs"]))


class TestProjectAccessControl(unittest.TestCase):

    def setUp(self):
        self.connection = sqlite3.connect(":memory:")
        self.connection.row_factory = sqlite3.Row

        self.connection.executescript("""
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

            INSERT INTO projects (id, name, created_by)
            VALUES (1, 'Project One', 10),
                   (2, 'Project Two', 20);

            INSERT INTO project_members (project_id, user_id)
            VALUES (1, 10), (1, 11), (2, 20);
        """)
        self.connection.commit()

    def tearDown(self):
        self.connection.close()

    def test_project_member_is_recognised(self):
        self.assertTrue(is_project_member(self.connection, 1, 11))

    def test_non_member_is_not_recognised(self):
        self.assertFalse(is_project_member(self.connection, 1, 99))

    def test_member_is_granted_project_access(self):
        result, status = check_project_membership(self.connection, 1, 11)
        self.assertEqual(status, 200)
        self.assertEqual(result["message"], "Project access granted.")

    def test_non_member_is_denied_project_access(self):
        result, status = check_project_membership(self.connection, 1, 99)
        self.assertEqual(status, 403)
        self.assertIn("error", result)

    def test_nonexistent_project_returns_not_found(self):
        result, status = check_project_membership(self.connection, 999, 11)
        self.assertEqual(status, 404)
        self.assertEqual(result["error"], "Project not found.")

    def test_membership_is_isolated_between_projects(self):
        self.assertTrue(is_project_member(self.connection, 1, 11))
        self.assertFalse(is_project_member(self.connection, 2, 11))

    def test_creator_has_access_when_recorded_as_member(self):
        result, status = check_project_membership(self.connection, 1, 10)
        self.assertEqual(status, 200)


if __name__ == "__main__":
    unittest.main()
