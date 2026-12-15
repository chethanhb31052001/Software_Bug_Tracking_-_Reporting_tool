
import sqlite3
import unittest

from sprint3.chethan.implementation.project_access_control import (
    is_project_member,
    check_project_membership
)


class TestWhiteBoxProjectAccessControl(unittest.TestCase):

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
        """)

        self.connection.executemany(
            "INSERT INTO projects VALUES (?, ?, ?)",
            [
                (1, "Project One", 10),
                (2, "Project Two", 20)
            ]
        )

        self.connection.executemany(
            "INSERT INTO project_members VALUES (?, ?)",
            [
                (1, 10),
                (1, 30),
                (2, 20),
                (2, 40)
            ]
        )

        self.connection.commit()

    def tearDown(self):
        self.connection.close()

    def test_existing_member_returns_true(self):
        self.assertTrue(
            is_project_member(self.connection, 1, 30)
        )

    def test_non_member_returns_false(self):
        self.assertFalse(
            is_project_member(self.connection, 1, 99)
        )

    def test_member_of_another_project_is_not_member(self):
        self.assertFalse(
            is_project_member(self.connection, 1, 40)
        )

    def test_nonexistent_project_returns_404(self):
        result, status_code = check_project_membership(
            self.connection, 99, 30
        )

        self.assertEqual(status_code, 404)
        self.assertEqual(result["error"], "Project not found.")

    def test_non_member_is_denied_access(self):
        result, status_code = check_project_membership(
            self.connection, 1, 99
        )

        self.assertEqual(status_code, 403)
        self.assertEqual(
            result["error"],
            "You are not a member of this project."
        )

    def test_member_is_granted_access(self):
        result, status_code = check_project_membership(
            self.connection, 1, 30
        )

        self.assertEqual(status_code, 200)
        self.assertEqual(
            result["message"],
            "Project access granted."
        )

    def test_creator_has_access_when_recorded_as_member(self):
        result, status_code = check_project_membership(
            self.connection, 1, 10
        )

        self.assertEqual(status_code, 200)
        self.assertEqual(
            result["message"],
            "Project access granted."
        )


if __name__ == "__main__":
    unittest.main()
