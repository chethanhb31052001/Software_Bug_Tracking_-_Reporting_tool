
import unittest
import sqlite3
import hashlib
import tempfile
import sys
from contextlib import closing
from pathlib import Path
from datetime import datetime, timezone, timedelta
from unittest.mock import patch

sys.path.insert(
    0, str(Path(__file__).resolve().parent.parent / "implementation")
)

import UR03_Implementation as ur03
import UR07_Implementation as ur07
import UR12_Implementation as ur12


class Sprint1Tests(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp_dir.cleanup)

        self.db = Path(self.temp_dir.name) / "test.db"

        for module in (ur03, ur07, ur12):
            patcher = patch.object(
                module, "DATABASE_PATH", self.db
            )
            patcher.start()
            self.addCleanup(patcher.stop)

        self.logout_client = ur03.app.test_client()
        self.project_client = ur07.app.test_client()
        self.members_client = ur12.app.test_client()

        self.valid_header = {
            "Authorization": "Bearer valid-token"
        }

        self.invalid_header = {
            "Authorization": "Bearer invalid-token"
        }

        self.expired_header = {
            "Authorization": "Bearer expired-token"
        }

        self.outsider_header = {
            "Authorization": "Bearer outsider-token"
        }

        now = datetime.now(timezone.utc)
        future = (now + timedelta(hours=1)).isoformat()
        past = (now - timedelta(hours=1)).isoformat()

        with closing(sqlite3.connect(self.db)) as conn, conn:
            conn.executescript("""
                CREATE TABLE users (
                    id INTEGER PRIMARY KEY,
                    name TEXT,
                    email TEXT
                );

                CREATE TABLE auth_tokens (
                    token_hash TEXT PRIMARY KEY,
                    user_id INTEGER,
                    expires_at TEXT
                );

                CREATE TABLE projects (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT UNIQUE,
                    description TEXT,
                    created_by INTEGER
                );

                CREATE TABLE project_members (
                    project_id INTEGER,
                    user_id INTEGER,
                    PRIMARY KEY (project_id, user_id)
                );

                INSERT INTO users VALUES
                    (1, 'Test User', 'user@example.com'),
                    (2, 'Outsider', 'other@example.com'),
                    (3, 'Member', 'member@example.com');

                INSERT INTO projects VALUES
                    (1, 'Existing Project', 'Testing', 1);

                INSERT INTO project_members VALUES
                    (1, 1), (1, 3);
            """)

            tokens = [
                ("valid-token", 1, future),
                ("expired-token", 1, past),
                ("outsider-token", 2, future)
            ]

            for token, user_id, expiry in tokens:
                token_hash = hashlib.sha256(
                    token.encode("utf-8")
                ).hexdigest()

                conn.execute(
                    "INSERT INTO auth_tokens VALUES (?, ?, ?)",
                    (token_hash, user_id, expiry)
                )

    # =====================================
    # UR03 - SIGN OUT (5 TEST CASES)
    # =====================================

    def test_UR03_TC01_valid_logout(self):
        response = self.logout_client.post(
            "/auth/logout",
            headers=self.valid_header
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.get_json()["message"],
            "Successfully signed out."
        )

        with closing(sqlite3.connect(self.db)) as conn, conn:
            token_hash = hashlib.sha256(
                b"valid-token"
            ).hexdigest()

            result = conn.execute(
                "SELECT 1 FROM auth_tokens WHERE token_hash = ?",
                (token_hash,)
            ).fetchone()

            self.assertIsNone(result)

    def test_UR03_TC02_missing_token(self):
        response = self.logout_client.post(
            "/auth/logout"
        )
        self.assertEqual(response.status_code, 401)

    def test_UR03_TC03_invalid_token(self):
        response = self.logout_client.post(
            "/auth/logout",
            headers=self.invalid_header
        )
        self.assertEqual(response.status_code, 401)

    def test_UR03_TC04_wrong_auth_format(self):
        response = self.logout_client.post(
            "/auth/logout",
            headers={"Authorization": "Basic valid-token"}
        )
        self.assertEqual(response.status_code, 401)

    def test_UR03_TC05_reuse_deleted_token(self):
        first = self.logout_client.post(
            "/auth/logout",
            headers=self.valid_header
        )

        second = self.logout_client.post(
            "/auth/logout",
            headers=self.valid_header
        )

        self.assertEqual(first.status_code, 200)
        self.assertEqual(second.status_code, 401)

    # =====================================
    # UR07 - CREATE PROJECT (8 TEST CASES)
    # =====================================

    def test_UR07_TC01_create_project(self):
        response = self.project_client.post(
            "/projects",
            json={
                "name": "New Project",
                "description": "Test description"
            },
            headers=self.valid_header
        )

        self.assertEqual(response.status_code, 201)

        data = response.get_json()

        self.assertEqual(data["name"], "New Project")
        self.assertEqual(data["created_by"], 1)

        with closing(sqlite3.connect(self.db)) as conn, conn:
            project = conn.execute(
                "SELECT name FROM projects WHERE id = ?",
                (data["id"],)
            ).fetchone()

            self.assertEqual(project[0], "New Project")

            membership = conn.execute(
                """
                SELECT user_id FROM project_members
                WHERE project_id = ? AND user_id = ?
                """,
                (data["id"], 1)
            ).fetchone()

            self.assertIsNotNone(membership)

    def test_UR07_TC02_missing_project_name(self):
        response = self.project_client.post(
            "/projects",
            json={"description": "Test"},
            headers=self.valid_header
        )
        self.assertEqual(response.status_code, 400)

    def test_UR07_TC03_invalid_input_type(self):
        response = self.project_client.post(
            "/projects",
            json={"name": 123},
            headers=self.valid_header
        )
        self.assertEqual(response.status_code, 400)

    def test_UR07_TC04_missing_token(self):
        response = self.project_client.post(
            "/projects",
            json={"name": "New Project"}
        )
        self.assertEqual(response.status_code, 401)

    def test_UR07_TC05_invalid_token(self):
        response = self.project_client.post(
            "/projects",
            json={"name": "New Project"},
            headers=self.invalid_header
        )
        self.assertEqual(response.status_code, 401)

    def test_UR07_TC06_expired_token(self):
        response = self.project_client.post(
            "/projects",
            json={"name": "New Project"},
            headers=self.expired_header
        )
        self.assertEqual(response.status_code, 401)

    def test_UR07_TC07_duplicate_project(self):
        response = self.project_client.post(
            "/projects",
            json={"name": "Existing Project"},
            headers=self.valid_header
        )
        self.assertEqual(response.status_code, 409)

    def test_UR07_TC08_invalid_json(self):
        response = self.project_client.post(
            "/projects",
            data="invalid json",
            content_type="application/json",
            headers=self.valid_header
        )
        self.assertEqual(response.status_code, 400)

    # =====================================
    # UR12 - LIST PROJECT MEMBERS (6 TESTS)
    # =====================================

    def test_UR12_TC01_list_members(self):
        response = self.members_client.get(
            "/projects/1/members",
            headers=self.valid_header
        )

        self.assertEqual(response.status_code, 200)

        members = response.get_json()["members"]

        self.assertEqual(len(members), 2)
        self.assertEqual(
            [member["id"] for member in members],
            [1, 3]
        )

    def test_UR12_TC02_missing_token(self):
        response = self.members_client.get(
            "/projects/1/members"
        )
        self.assertEqual(response.status_code, 401)

    def test_UR12_TC03_invalid_token(self):
        response = self.members_client.get(
            "/projects/1/members",
            headers=self.invalid_header
        )
        self.assertEqual(response.status_code, 401)

    def test_UR12_TC04_expired_token(self):
        response = self.members_client.get(
            "/projects/1/members",
            headers=self.expired_header
        )
        self.assertEqual(response.status_code, 401)

    def test_UR12_TC05_project_not_found(self):
        response = self.members_client.get(
            "/projects/999/members",
            headers=self.valid_header
        )
        self.assertEqual(response.status_code, 404)

    def test_UR12_TC06_unauthorized_member(self):
        response = self.members_client.get(
            "/projects/1/members",
            headers=self.outsider_header
        )
        self.assertEqual(response.status_code, 403)


if __name__ == "__main__":
    unittest.main(verbosity=2)
