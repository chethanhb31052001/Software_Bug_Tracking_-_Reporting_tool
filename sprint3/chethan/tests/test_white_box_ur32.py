
import sqlite3
import unittest

from sprint3.chethan.implementation.bug_status_filter import (
    filter_bugs_by_status
)


class TestWhiteBoxBugStatusFilter(unittest.TestCase):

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

        self.connection.executemany("""
            INSERT INTO bugs (
                id, project_id, title, description, severity,
                priority, status, reporter_id, assignee_id,
                created_at, updated_at
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, [
            (1, 1, "Bug One", "First bug", "high", "urgent",
             "new", 1, 2, "2026-12-15", "2026-12-15"),
            (2, 1, "Bug Two", "Second bug", "low", "normal",
             "resolved", 1, 3, "2026-12-15", "2026-12-15"),
            (3, 2, "Bug Three", "Third bug", "medium", "high",
             "new", 2, 4, "2026-12-15", "2026-12-15")
        ])

        self.connection.commit()

    def tearDown(self):
        self.connection.close()

    def test_invalid_status_takes_rejection_branch(self):
        result, status_code = filter_bugs_by_status(
            self.connection, 1, "invalid"
        )

        self.assertEqual(status_code, 400)
        self.assertEqual(
            result, {"error": "Invalid status filter."}
        )

    def test_valid_status_takes_query_branch(self):
        result, status_code = filter_bugs_by_status(
            self.connection, 1, "new"
        )

        self.assertEqual(status_code, 200)
        self.assertEqual(
            [bug["id"] for bug in result["bugs"]], [1]
        )

    def test_valid_status_with_no_matching_rows(self):
        result, status_code = filter_bugs_by_status(
            self.connection, 1, "closed"
        )

        self.assertEqual(status_code, 200)
        self.assertEqual(result["bugs"], [])

    def test_query_excludes_bugs_from_other_projects(self):
        result, status_code = filter_bugs_by_status(
            self.connection, 1, "new"
        )

        self.assertEqual(status_code, 200)
        self.assertTrue(
            all(bug["id"] != 3 for bug in result["bugs"])
        )


if __name__ == "__main__":
    unittest.main()
