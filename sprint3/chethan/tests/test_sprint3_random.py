
import random
import sqlite3
import unittest

from sprint3.chethan.implementation.bug_status_filter import (
    filter_bugs_by_status
)


class TestRandomBugStatusFilter(unittest.TestCase):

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

        self.rng = random.Random(42)
        self.generate_random_bugs()

    def generate_random_bugs(self):
        statuses = ["new", "in_progress", "resolved", "closed"]
        severities = ["low", "medium", "high"]
        priorities = ["low", "normal", "high", "urgent"]

        self.generated_bugs = []

        for bug_id in range(1, 101):
            bug = (
                bug_id,
                self.rng.randint(1, 5),
                f"Random Bug {bug_id}",
                f"Description for bug {bug_id}",
                self.rng.choice(severities),
                self.rng.choice(priorities),
                self.rng.choice(statuses),
                self.rng.randint(1, 10),
                self.rng.randint(1, 10),
                "2026-12-14",
                "2026-12-14"
            )
            self.generated_bugs.append(bug)

        self.connection.executemany("""
            INSERT INTO bugs (
                id, project_id, title, description, severity,
                priority, status, reporter_id, assignee_id,
                created_at, updated_at
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, self.generated_bugs)

        self.connection.commit()

    def tearDown(self):
        self.connection.close()

    def test_random_status_filter_matches_expected_records(self):
        statuses = ["new", "in_progress", "resolved", "closed"]

        for project_id in range(1, 6):
            for selected_status in statuses:
                expected_ids = [
                    bug[0] for bug in self.generated_bugs
                    if bug[1] == project_id and bug[6] == selected_status
                ]

                result, status_code = filter_bugs_by_status(
                    self.connection, project_id, selected_status
                )

                actual_ids = [bug["id"] for bug in result["bugs"]]

                self.assertEqual(status_code, 200)
                self.assertEqual(actual_ids, expected_ids)

    def test_random_invalid_status_is_rejected(self):
        invalid_statuses = [
            "unknown", "pending", "", "NEW", "cancelled"
        ]

        for invalid_status in invalid_statuses:
            result, status_code = filter_bugs_by_status(
                self.connection, 1, invalid_status
            )

            self.assertEqual(status_code, 400)
            self.assertIn("error", result)


if __name__ == "__main__":
    unittest.main()
