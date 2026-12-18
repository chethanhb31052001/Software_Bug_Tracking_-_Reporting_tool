
import random
import sqlite3
import unittest

from sprint3.chethan.implementation.project_member_management import (
    remove_project_member
)


class TestRandomProjectMemberRemoval(unittest.TestCase):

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

        self.rng = random.Random(42)

    def tearDown(self):
        self.connection.close()

    def test_random_eligible_members_can_be_removed(self):
        for project_id in range(1, 21):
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

            result, status_code = remove_project_member(
                self.connection, project_id, creator_id, member_id
            )

            self.assertEqual(status_code, 200)

            remaining_member = self.connection.execute(
                """
                SELECT 1 FROM project_members
                WHERE project_id = ? AND user_id = ?
                """,
                (project_id, member_id)
            ).fetchone()

            self.assertIsNone(remaining_member)

    def test_random_members_with_open_bugs_cannot_be_removed(self):
        open_statuses = ["new", "in_progress"]

        for project_id in range(21, 41):
            creator_id = project_id * 100
            member_id = creator_id + self.rng.randint(1, 50)
            bug_status = self.rng.choice(open_statuses)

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

            self.connection.execute(
                "INSERT INTO bugs VALUES (?, ?, ?, ?)",
                (project_id, project_id, member_id, bug_status)
            )

            result, status_code = remove_project_member(
                self.connection, project_id, creator_id, member_id
            )

            self.assertEqual(status_code, 409)
            self.assertEqual(result["open_assigned_bugs"], 1)

            remaining_member = self.connection.execute(
                """
                SELECT 1 FROM project_members
                WHERE project_id = ? AND user_id = ?
                """,
                (project_id, member_id)
            ).fetchone()

            self.assertIsNotNone(remaining_member)


if __name__ == "__main__":
    unittest.main()
