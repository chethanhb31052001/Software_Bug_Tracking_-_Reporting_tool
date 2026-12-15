
import random
import sqlite3
import unittest

from sprint3.chethan.implementation.project_access_control import (
    is_project_member,
    check_project_membership
)


class TestRandomProjectAccessControl(unittest.TestCase):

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

        self.rng = random.Random(42)

    def tearDown(self):
        self.connection.close()

    def test_random_members_receive_project_access(self):
        for project_id in range(1, 31):
            creator_id = project_id * 100
            member_id = creator_id + self.rng.randint(1, 50)

            self.connection.execute(
                "INSERT INTO projects VALUES (?, ?, ?)",
                (project_id, f"Project {project_id}", creator_id)
            )

            self.connection.execute(
                "INSERT INTO project_members VALUES (?, ?)",
                (project_id, creator_id)
            )

            self.connection.execute(
                "INSERT INTO project_members VALUES (?, ?)",
                (project_id, member_id)
            )

            self.assertTrue(
                is_project_member(
                    self.connection, project_id, member_id
                )
            )

            result, status_code = check_project_membership(
                self.connection, project_id, member_id
            )

            self.assertEqual(status_code, 200)
            self.assertEqual(
                result["message"], "Project access granted."
            )

    def test_random_non_members_are_denied_access(self):
        for project_id in range(31, 61):
            creator_id = project_id * 100
            member_id = creator_id + self.rng.randint(1, 50)
            non_member_id = creator_id + 1000

            self.connection.execute(
                "INSERT INTO projects VALUES (?, ?, ?)",
                (project_id, f"Project {project_id}", creator_id)
            )

            self.connection.execute(
                "INSERT INTO project_members VALUES (?, ?)",
                (project_id, creator_id)
            )

            self.connection.execute(
                "INSERT INTO project_members VALUES (?, ?)",
                (project_id, member_id)
            )

            self.assertFalse(
                is_project_member(
                    self.connection, project_id, non_member_id
                )
            )

            result, status_code = check_project_membership(
                self.connection, project_id, non_member_id
            )

            self.assertEqual(status_code, 403)
            self.assertIn("error", result)

    def test_random_nonexistent_projects_return_not_found(self):
        for project_id in range(61, 81):
            user_id = self.rng.randint(1, 10000)

            result, status_code = check_project_membership(
                self.connection, project_id, user_id
            )

            self.assertEqual(status_code, 404)
            self.assertEqual(result["error"], "Project not found.")


if __name__ == "__main__":
    unittest.main()
