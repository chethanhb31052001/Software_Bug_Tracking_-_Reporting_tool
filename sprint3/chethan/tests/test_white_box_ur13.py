
import sqlite3
import unittest

from sprint3.chethan.implementation.project_member_management import (
    remove_project_member
)


class TestWhiteBoxProjectMemberRemoval(unittest.TestCase):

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
        """)

        self.connection.execute(
            "INSERT INTO projects VALUES (1, 'Project One', 10)"
        )

        self.connection.executemany(
            "INSERT INTO project_members VALUES (?, ?)",
            [(1, 10), (1, 20), (1, 30), (1, 40)]
        )

        self.connection.commit()

    def tearDown(self):
        self.connection.close()

    def test_nonexistent_project_returns_404(self):
        result, status_code = remove_project_member(
            self.connection, 99, 10, 20
        )

        self.assertEqual(status_code, 404)
        self.assertEqual(result["error"], "Project not found.")

    def test_non_creator_requester_returns_403(self):
        result, status_code = remove_project_member(
            self.connection, 1, 20, 30
        )

        self.assertEqual(status_code, 403)
        self.assertIn("Only the project creator", result["error"])

    def test_creator_cannot_remove_themselves(self):
        result, status_code = remove_project_member(
            self.connection, 1, 10, 10
        )

        self.assertEqual(status_code, 400)
        self.assertEqual(
            result["error"],
            "The project creator cannot be removed."
        )

    def test_non_member_returns_404(self):
        result, status_code = remove_project_member(
            self.connection, 1, 10, 99
        )

        self.assertEqual(status_code, 404)
        self.assertEqual(
            result["error"],
            "That user is not a project member."
        )

    def test_member_with_open_bug_returns_409(self):
        self.connection.execute(
            "INSERT INTO bugs VALUES (1, 1, 20, 'in_progress')"
        )
        self.connection.commit()

        result, status_code = remove_project_member(
            self.connection, 1, 10, 20
        )

        self.assertEqual(status_code, 409)
        self.assertEqual(result["open_assigned_bugs"], 1)

    def test_eligible_member_is_removed_successfully(self):
        result, status_code = remove_project_member(
            self.connection, 1, 10, 20
        )

        self.assertEqual(status_code, 200)
        self.assertEqual(result["message"], "Project member removed.")

        member = self.connection.execute(
            """
            SELECT 1 FROM project_members
            WHERE project_id = 1 AND user_id = 20
            """
        ).fetchone()

        self.assertIsNone(member)

    def test_resolved_bug_does_not_prevent_removal(self):
        self.connection.execute(
            "INSERT INTO bugs VALUES (2, 1, 30, 'resolved')"
        )
        self.connection.commit()

        result, status_code = remove_project_member(
            self.connection, 1, 10, 30
        )

        self.assertEqual(status_code, 200)

    def test_closed_bug_does_not_prevent_removal(self):
        self.connection.execute(
            "INSERT INTO bugs VALUES (3, 1, 40, 'closed')"
        )
        self.connection.commit()

        result, status_code = remove_project_member(
            self.connection, 1, 10, 40
        )

        self.assertEqual(status_code, 200)


if __name__ == "__main__":
    unittest.main()
