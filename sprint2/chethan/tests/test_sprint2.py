import sqlite3
import unittest

from sprint2.chethan.implementation.password_security import (
    hash_password,
    verify_password
)
from sprint2.chethan.implementation.project_access import (
    get_user_projects
)
from sprint2.chethan.implementation.project_management import (
    update_project
)


class TestPasswordSecurity(unittest.TestCase):

    def test_password_is_stored_as_hash_not_plain_text(self):
        password = "TestPass123"
        stored_hash = hash_password(password)

        self.assertNotEqual(stored_hash, password)
        self.assertIn("$", stored_hash)
        self.assertTrue(verify_password(password, stored_hash))

    def test_password_verification_rejects_wrong_password(self):
        stored_hash = hash_password("TestPass123")

        self.assertFalse(
            verify_password("WrongPass123", stored_hash)
        )

    def test_each_password_receives_a_unique_salt(self):
        first_hash = hash_password("TestPass123")
        second_hash = hash_password("TestPass123")

        self.assertNotEqual(first_hash, second_hash)


class TestProjectAccess(unittest.TestCase):

    def setUp(self):
        self.connection = sqlite3.connect(":memory:")
        self.connection.row_factory = sqlite3.Row

        self.connection.executescript("""
            CREATE TABLE projects (
                id INTEGER PRIMARY KEY,
                name TEXT,
                description TEXT,
                created_by INTEGER,
                created_at TEXT
            );

            CREATE TABLE project_members (
                project_id INTEGER,
                user_id INTEGER
            );
        """)

        self.connection.executemany(
            """
            INSERT INTO projects
                (id, name, description, created_by, created_at)
            VALUES (?, ?, ?, ?, ?)
            """,
            [
                (1, "Project One", "First project", 1, "2026-12-01"),
                (2, "Project Two", "Second project", 2, "2026-12-02"),
                (3, "Project Three", "Third project", 1, "2026-12-03")
            ]
        )

        self.connection.executemany(
            """
            INSERT INTO project_members (project_id, user_id)
            VALUES (?, ?)
            """,
            [
                (1, 1),
                (2, 2),
                (3, 1)
            ]
        )

        self.connection.commit()

    def tearDown(self):
        self.connection.close()

    def test_user_receives_only_their_associated_projects(self):
        projects = get_user_projects(self.connection, 1)

        self.assertEqual(
            [project["id"] for project in projects],
            [1, 3]
        )

    def test_projects_are_isolated_between_users(self):
        first_user_projects = get_user_projects(self.connection, 1)
        second_user_projects = get_user_projects(self.connection, 2)

        self.assertEqual(
            [project["id"] for project in first_user_projects],
            [1, 3]
        )

        self.assertEqual(
            [project["id"] for project in second_user_projects],
            [2]
        )

    def test_user_with_no_projects_receives_empty_list(self):
        projects = get_user_projects(self.connection, 99)

        self.assertEqual(projects, [])


class TestProjectManagement(unittest.TestCase):

    def setUp(self):
        self.connection = sqlite3.connect(":memory:")
        self.connection.row_factory = sqlite3.Row

        self.connection.execute("""
            CREATE TABLE projects (
                id INTEGER PRIMARY KEY,
                name TEXT UNIQUE NOT NULL,
                description TEXT,
                created_by INTEGER,
                created_at TEXT
            )
        """)

        self.connection.executemany(
            """
            INSERT INTO projects
                (id, name, description, created_by, created_at)
            VALUES (?, ?, ?, ?, ?)
            """,
            [
                (1, "Project One", "Original description", 1, "2026-12-01"),
                (2, "Project Two", "Another description", 2, "2026-12-02")
            ]
        )

        self.connection.commit()

    def tearDown(self):
        self.connection.close()

    def test_creator_can_update_project_name_and_description(self):
        result, status_code = update_project(
            self.connection,
            1,
            1,
            {
                "name": "Updated Project",
                "description": "Updated description"
            }
        )

        self.assertEqual(status_code, 200)
        self.assertEqual(result["message"], "Project updated.")

        project = self.connection.execute(
            "SELECT name, description FROM projects WHERE id = ?",
            (1,)
        ).fetchone()

        self.assertEqual(project["name"], "Updated Project")
        self.assertEqual(project["description"], "Updated description")

    def test_non_creator_cannot_update_project(self):
        result, status_code = update_project(
            self.connection,
            1,
            2,
            {"name": "Unauthorised Update"}
        )

        self.assertEqual(status_code, 403)

    def test_duplicate_project_name_is_rejected(self):
        result, status_code = update_project(
            self.connection,
            1,
            1,
            {"name": "Project Two"}
        )

        self.assertEqual(status_code, 409)

    def test_blank_project_name_is_rejected(self):
        result, status_code = update_project(
            self.connection,
            1,
            1,
            {"name": "   "}
        )

        self.assertEqual(status_code, 400)

    def test_invalid_description_type_is_rejected(self):
        result, status_code = update_project(
            self.connection,
            1,
            1,
            {"description": 123}
        )

        self.assertEqual(status_code, 400)

    def test_empty_update_is_rejected(self):
        result, status_code = update_project(
            self.connection,
            1,
            1,
            {}
        )

        self.assertEqual(status_code, 400)

    def test_nonexistent_project_is_rejected(self):
        result, status_code = update_project(
            self.connection,
            999,
            1,
            {"name": "New Name"}
        )

        self.assertEqual(status_code, 404)


if __name__ == "__main__":
    unittest.main()