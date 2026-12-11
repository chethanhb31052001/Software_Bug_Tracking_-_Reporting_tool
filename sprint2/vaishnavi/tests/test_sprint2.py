
import unittest
import sqlite3
import tempfile
import hashlib
import csv
import io
import sys

from contextlib import closing, redirect_stdout
from pathlib import Path
from datetime import datetime, timezone, timedelta
from unittest.mock import patch

sys.path.insert(
    0, str(Path(__file__).resolve().parent.parent / "implementation")
)

with redirect_stdout(io.StringIO()):
    import UR17_Implementation as ur17

import UR33_Implementation as ur33
import UR35_Implementation as ur35


class Sprint2Tests(unittest.TestCase):

    def setUp(self):
        memory = sqlite3.connect(":memory:")
        self.addCleanup(memory.close)

        memory.execute("""
            CREATE TABLE bugs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                environment TEXT
            )
        """)

        p = patch.object(ur17, "connection", memory)
        p.start()
        self.addCleanup(p.stop)

        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)

        self.db = Path(temp.name) / "test.db"

        for module in (ur33, ur35):
            p = patch.object(
                module, "DATABASE_PATH", self.db
            )
            p.start()
            self.addCleanup(p.stop)

        self.search = ur33.app.test_client()
        self.export = ur35.app.test_client()

        self.valid = {
            "Authorization": "Bearer valid"
        }

        self.invalid = {
            "Authorization": "Bearer invalid"
        }

        self.expired = {
            "Authorization": "Bearer expired"
        }

        self.outsider = {
            "Authorization": "Bearer outsider"
        }

        now = datetime.now(timezone.utc)

        with closing(sqlite3.connect(self.db)) as conn, conn:
            conn.executescript("""
                CREATE TABLE auth_tokens (
                    token_hash TEXT PRIMARY KEY,
                    user_id INTEGER,
                    expires_at TEXT
                );

                CREATE TABLE project_members (
                    project_id INTEGER,
                    user_id INTEGER
                );

                INSERT INTO project_members
                VALUES (1,1), (3,1);

                CREATE TABLE bugs (
                    id INTEGER PRIMARY KEY,
                    project_id INTEGER,
                    title TEXT,
                    description TEXT,
                    reproduction_steps TEXT,
                    expected_result TEXT,
                    actual_result TEXT,
                    environment TEXT,
                    severity TEXT,
                    priority TEXT,
                    status TEXT,
                    reporter_id INTEGER,
                    assignee_id INTEGER,
                    created_at TEXT,
                    updated_at TEXT
                );

                INSERT INTO bugs (
                    id, project_id, title,
                    severity, priority, environment
                ) VALUES
                    (1,1,'Login, error',
                     'high','urgent','Windows 11'),
                    (2,1,'Display error',
                     'high','normal','Linux'),
                    (3,1,'Minor error',
                     'low','urgent','Chrome'),
                    (4,2,'Other project',
                     'high','urgent','Edge');
            """)

            tokens = [
                ("valid", 1, now + timedelta(hours=1)),
                ("expired", 1, now - timedelta(hours=1)),
                ("outsider", 2, now + timedelta(hours=1))
            ]

            for token, user, expiry in tokens:
                token_hash = hashlib.sha256(
                    token.encode()
                ).hexdigest()

                conn.execute(
                    "INSERT INTO auth_tokens VALUES (?,?,?)",
                    (token_hash, user, expiry.isoformat())
                )

    # =========================================
    # UR17 - INCLUDE BUG ENVIRONMENT DETAILS
    # =========================================

    def test_UR17_TC01_create(self):
        bug = ur17.create_bug(
            "Login error", "Windows 11"
        )

        result = ur17.connection.execute(
            "SELECT title, environment FROM bugs WHERE id=?",
            (bug,)
        ).fetchone()

        self.assertEqual(
            result, ("Login error", "Windows 11")
        )

    def test_UR17_TC02_retrieve(self):
        bug = ur17.create_bug("Error", "Chrome")

        self.assertEqual(
            ur17.get_bug(bug), ("Chrome",)
        )

    def test_UR17_TC03_update(self):
        bug = ur17.create_bug("Error", "Chrome")

        ur17.edit_bug(bug, "Edge")

        self.assertEqual(
            ur17.get_bug(bug), ("Edge",)
        )

    def test_UR17_TC04_optional_environment(self):
        bug = ur17.create_bug("Error", None)

        self.assertEqual(
            ur17.get_bug(bug), (None,)
        )

    def test_UR17_TC05_missing_bug(self):
        self.assertIsNone(ur17.get_bug(999))

    # =========================================
    # UR33 - FILTER BY SEVERITY AND PRIORITY
    # =========================================

    def check_search(self, query, expected, project=1):
        response = self.search.get(
            f"/projects/{project}/bugs/search",
            query_string=query
        )

        self.assertEqual(response.status_code, 200)

        ids = [
            bug["id"]
            for bug in response.get_json()["bugs"]
        ]

        self.assertEqual(ids, expected)

    def test_UR33_TC01_severity(self):
        self.check_search(
            {"severity": "high"}, [1, 2]
        )

    def test_UR33_TC02_priority(self):
        self.check_search(
            {"priority": "urgent"}, [1, 3]
        )

    def test_UR33_TC03_both(self):
        self.check_search(
            {
                "severity": "high",
                "priority": "urgent"
            },
            [1]
        )

    def test_UR33_TC04_no_filters(self):
        self.check_search({}, [1, 2, 3])

    def test_UR33_TC05_invalid_severity(self):
        response = self.search.get(
            "/projects/1/bugs/search?severity=wrong"
        )

        self.assertEqual(response.status_code, 400)

        self.assertEqual(
            response.get_json()["error"],
            "Invalid severity filter."
        )

    def test_UR33_TC06_invalid_priority(self):
        response = self.search.get(
            "/projects/1/bugs/search?priority=wrong"
        )

        self.assertEqual(response.status_code, 400)

        self.assertEqual(
            response.get_json()["error"],
            "Invalid priority filter."
        )

    def test_UR33_TC07_no_matches(self):
        self.check_search(
            {"severity": "critical"}, []
        )

    def test_UR33_TC08_project_isolation(self):
        self.check_search(
            {"severity": "high"}, [4], project=2
        )

    # =========================================
    # UR35 - EXPORT BUGS TO CSV
    # =========================================

    def get_export(self, headers=None, project=1):
        return self.export.get(
            f"/projects/{project}/bugs/export",
            headers=headers
        )

    def csv_rows(self, response):
        self.assertEqual(response.status_code, 200)

        return list(
            csv.reader(
                io.StringIO(
                    response.get_data(as_text=True)
                )
            )
        )

    def test_UR35_TC01_valid_export(self):
        response = self.get_export(self.valid)

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.mimetype, "text/csv")

        self.assertEqual(
            len(self.csv_rows(response)), 4
        )

    def test_UR35_TC02_missing_token(self):
        response = self.get_export()

        self.assertEqual(response.status_code, 401)

    def test_UR35_TC03_invalid_token(self):
        response = self.get_export(self.invalid)

        self.assertEqual(response.status_code, 401)

    def test_UR35_TC04_expired_token(self):
        response = self.get_export(self.expired)

        self.assertEqual(response.status_code, 401)

    def test_UR35_TC05_non_member(self):
        response = self.get_export(self.outsider)

        self.assertEqual(response.status_code, 403)

    def test_UR35_TC06_headers_filename(self):
        response = self.get_export(self.valid)

        self.assertEqual(
            response.headers["Content-Disposition"],
            'attachment; filename="project_1_bugs.csv"'
        )

        expected_headers = [
            "id",
            "title",
            "description",
            "reproduction_steps",
            "expected_result",
            "actual_result",
            "environment",
            "severity",
            "priority",
            "status",
            "reporter_id",
            "assignee_id",
            "created_at",
            "updated_at"
        ]

        self.assertEqual(
            self.csv_rows(response)[0],
            expected_headers
        )

    def test_UR35_TC07_empty_project(self):
        response = self.get_export(
            self.valid, project=3
        )

        rows = self.csv_rows(response)

        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0][0], "id")

    def test_UR35_TC08_project_data(self):
        response = self.get_export(self.valid)

        rows = self.csv_rows(response)

        self.assertEqual(
            [row[0] for row in rows[1:]],
            ["1", "2", "3"]
        )

        self.assertEqual(rows[1][1], "Login, error")
        self.assertEqual(rows[1][6], "Windows 11")


if __name__ == "__main__":
    unittest.main(verbosity=2)
