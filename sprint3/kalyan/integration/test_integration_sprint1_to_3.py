"""
Integration tests across Kalyan's Sprint 1, 2 and 3 modules.

Each test runs a complete bug workflow on one database, passing the
output of one sprint's module to the next:

Sprint 1: create_bug (UR14, UR18), list_project_bugs (UR20),
          get_bug (UR21), edit_bug (UR22)
Sprint 2: create_bug_without_duplicates (UR23), update_bug_status
          (UR24, UR25), assign_bug (UR26)
Sprint 3: clear_bug_assignment (UR27), list_assigned_bugs (UR28),
          add_bug_comment (UR29), list_bug_comments (UR30)

Run from the repository root:
    python -m unittest sprint3.kalyan.integration.test_integration_sprint1_to_3 -v
"""

import sqlite3
import unittest

from sprint1.kalyan.implementation.bug_editing import edit_bug
from sprint1.kalyan.implementation.bug_viewing import (
    get_bug,
    list_project_bugs
)
from sprint2.kalyan.implementation.bug_assignment import assign_bug
from sprint2.kalyan.implementation.bug_workflow import (
    get_status_history,
    update_bug_status
)
from sprint2.kalyan.implementation.duplicate_detection import (
    create_bug_without_duplicates
)
from sprint3.kalyan.implementation.assignment_tracking import (
    clear_bug_assignment,
    list_assigned_bugs
)
from sprint3.kalyan.implementation.bug_comments import (
    add_bug_comment,
    list_bug_comments
)

PROJECT = 1
OTHER_PROJECT = 2
REPORTER = 1
DEVELOPER = 2
OUTSIDER = 3


def create_database():
    """All tables used by the Sprint 1-3 modules, as in the shared app."""

    connection = sqlite3.connect(":memory:")
    connection.row_factory = sqlite3.Row
    connection.executescript("""
        CREATE TABLE project_members (
            project_id INTEGER NOT NULL,
            user_id INTEGER NOT NULL,
            PRIMARY KEY (project_id, user_id)
        );
        CREATE TABLE bugs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            project_id INTEGER NOT NULL,
            reporter_id INTEGER NOT NULL,
            assignee_id INTEGER,
            title TEXT NOT NULL,
            description TEXT NOT NULL,
            reproduction_steps TEXT NOT NULL DEFAULT '',
            expected_result TEXT NOT NULL DEFAULT '',
            actual_result TEXT NOT NULL DEFAULT '',
            environment TEXT NOT NULL DEFAULT '',
            severity TEXT NOT NULL DEFAULT 'medium',
            priority TEXT NOT NULL DEFAULT 'normal',
            status TEXT NOT NULL DEFAULT 'new',
            resolution TEXT NOT NULL DEFAULT '',
            created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
            updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
        );
        CREATE TABLE bug_status_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            bug_id INTEGER NOT NULL,
            changed_by INTEGER NOT NULL,
            old_status TEXT NOT NULL,
            new_status TEXT NOT NULL,
            changed_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
        );
        CREATE TABLE bug_comments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            bug_id INTEGER NOT NULL,
            user_id INTEGER NOT NULL,
            comment_text TEXT NOT NULL,
            created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
        );
    """)
    connection.executemany(
        "INSERT INTO project_members (project_id, user_id) VALUES (?, ?)",
        [(PROJECT, REPORTER), (PROJECT, DEVELOPER),
         (OTHER_PROJECT, OUTSIDER)]
    )
    connection.commit()
    return connection


class IntegrationTestCase(unittest.TestCase):

    def setUp(self):
        self.db = create_database()

    def tearDown(self):
        self.db.close()

    def submit(self, title, project=PROJECT, user=REPORTER, **extra):
        data = {"title": title, "description": "Found during testing."}
        data.update(extra)
        return create_bug_without_duplicates(self.db, project, user, data)


class TestFullBugLifecycle(IntegrationTestCase):
    """IT-01: one bug through every Sprint 1-3 module in order."""

    def test_IT01_bug_lifecycle_across_all_three_sprints(self):
        # Sprint 1 + 2: submit with severity; a duplicate is rejected.
        bug, status = self.submit("Login fails", severity="high")
        self.assertEqual(status, 201)
        bug_id = bug["id"]
        self.assertEqual(self.submit("LOGIN FAILS")[1], 409)

        # Sprint 2: assign to the developer.
        self.assertEqual(
            assign_bug(self.db, PROJECT, bug_id, REPORTER,
                       {"assignee_id": DEVELOPER})[1], 200)

        # Sprint 3: the developer sees it in "assigned to me".
        mine, _ = list_assigned_bugs(self.db, PROJECT, DEVELOPER)
        self.assertEqual([b["id"] for b in mine["bugs"]], [bug_id])

        # Sprint 3: the developer comments; Sprint 2: status changes.
        self.assertEqual(
            add_bug_comment(self.db, PROJECT, bug_id, DEVELOPER,
                            {"comment_text": "Reproduced on Chrome."})[1],
            201)
        self.assertEqual(
            update_bug_status(self.db, PROJECT, bug_id, DEVELOPER,
                              {"status": "in_progress"})[1], 200)

        # Sprint 3: clear the assignment, then Sprint 2: reassign.
        cleared, status = clear_bug_assignment(
            self.db, PROJECT, bug_id, REPORTER, {"assignee_id": None})
        self.assertEqual((status, cleared["previous_assignee_id"]),
                         (200, DEVELOPER))
        self.assertEqual(
            list_assigned_bugs(self.db, PROJECT, DEVELOPER)[0]["bugs"], [])
        self.assertEqual(
            assign_bug(self.db, PROJECT, bug_id, REPORTER,
                       {"assignee_id": REPORTER})[1], 200)

        # Sprint 1: the bug details show the final state.
        details, _ = get_bug(self.db, PROJECT, bug_id, REPORTER)
        self.assertEqual(
            (details["assignee_id"], details["status"], details["severity"]),
            (REPORTER, "in_progress", "high"))

        # Sprint 2 history and Sprint 3 comments are both kept.
        history = get_status_history(self.db, bug_id)
        self.assertEqual(
            [(h["old_status"], h["new_status"]) for h in history],
            [("new", "in_progress")])
        comments, _ = list_bug_comments(self.db, PROJECT, bug_id, REPORTER)
        self.assertEqual(
            [c["comment_text"] for c in comments["comments"]],
            ["Reproduced on Chrome."])


class TestModuleInteractions(IntegrationTestCase):

    def test_IT02_editing_a_bug_keeps_comments_and_assignment(self):
        bug_id = self.submit("Search is slow")[0]["id"]
        assign_bug(self.db, PROJECT, bug_id, REPORTER,
                   {"assignee_id": DEVELOPER})
        add_bug_comment(self.db, PROJECT, bug_id, DEVELOPER,
                        {"comment_text": "Index is missing."})

        self.assertEqual(
            edit_bug(self.db, PROJECT, bug_id, REPORTER,
                     {"title": "Search is very slow"})[1], 200)

        mine, _ = list_assigned_bugs(self.db, PROJECT, DEVELOPER)
        self.assertEqual(mine["bugs"][0]["title"], "Search is very slow")
        comments, _ = list_bug_comments(self.db, PROJECT, bug_id, REPORTER)
        self.assertEqual(len(comments["comments"]), 1)

    def test_IT03_resolved_title_reuse_keeps_comments_separate(self):
        first_id = self.submit("Crash on save")[0]["id"]
        add_bug_comment(self.db, PROJECT, first_id, REPORTER,
                        {"comment_text": "First report."})
        update_bug_status(self.db, PROJECT, first_id, REPORTER,
                          {"status": "resolved"})

        second, status = self.submit("Crash on save")
        self.assertEqual(status, 201)

        second_comments, _ = list_bug_comments(
            self.db, PROJECT, second["id"], REPORTER)
        self.assertEqual(second_comments["comments"], [])
        first_comments, _ = list_bug_comments(
            self.db, PROJECT, first_id, REPORTER)
        self.assertEqual(len(first_comments["comments"]), 1)

    def test_IT04_assigned_list_matches_project_bug_list(self):
        for title in ("Bug A", "Bug B", "Bug C"):
            bug_id = self.submit(title)[0]["id"]
            if title != "Bug B":
                assign_bug(self.db, PROJECT, bug_id, REPORTER,
                           {"assignee_id": DEVELOPER})

        all_bugs, _ = list_project_bugs(self.db, PROJECT, DEVELOPER)
        expected = [b["id"] for b in all_bugs["bugs"]
                    if b["assignee_id"] == DEVELOPER]
        mine, _ = list_assigned_bugs(self.db, PROJECT, DEVELOPER)
        self.assertEqual([b["id"] for b in mine["bugs"]], expected)
        self.assertEqual(len(expected), 2)

    def test_IT05_project_isolation_holds_across_modules(self):
        other_id = self.submit("Payment error", project=OTHER_PROJECT,
                               user=OUTSIDER)[0]["id"]

        self.assertEqual(
            get_bug(self.db, PROJECT, other_id, REPORTER)[1], 404)
        self.assertEqual(
            assign_bug(self.db, PROJECT, other_id, REPORTER,
                       {"assignee_id": DEVELOPER})[1], 404)
        self.assertEqual(
            clear_bug_assignment(self.db, PROJECT, other_id, REPORTER,
                                 {"assignee_id": None})[1], 404)
        self.assertEqual(
            add_bug_comment(self.db, PROJECT, other_id, REPORTER,
                            {"comment_text": "Wrong project."})[1], 404)
        self.assertEqual(
            list_bug_comments(self.db, PROJECT, other_id, REPORTER)[1], 404)

    def test_IT06_non_member_is_blocked_by_every_module(self):
        bug_id = self.submit("Logout fails")[0]["id"]

        results = [
            self.submit("New bug", user=OUTSIDER)[1],
            list_project_bugs(self.db, PROJECT, OUTSIDER)[1],
            get_bug(self.db, PROJECT, bug_id, OUTSIDER)[1],
            edit_bug(self.db, PROJECT, bug_id, OUTSIDER,
                     {"title": "Changed"})[1],
            update_bug_status(self.db, PROJECT, bug_id, OUTSIDER,
                              {"status": "closed"})[1],
            assign_bug(self.db, PROJECT, bug_id, OUTSIDER,
                       {"assignee_id": REPORTER})[1],
            clear_bug_assignment(self.db, PROJECT, bug_id, OUTSIDER,
                                 {"assignee_id": None})[1],
            list_assigned_bugs(self.db, PROJECT, OUTSIDER)[1],
            add_bug_comment(self.db, PROJECT, bug_id, OUTSIDER,
                            {"comment_text": "Hello"})[1],
            list_bug_comments(self.db, PROJECT, bug_id, OUTSIDER)[1],
        ]

        self.assertEqual(results, [403] * 10)

    def test_IT07_empty_request_does_not_clear_assignment(self):
        bug_id = self.submit("Profile page error")[0]["id"]
        assign_bug(self.db, PROJECT, bug_id, REPORTER,
                   {"assignee_id": DEVELOPER})

        self.assertEqual(
            clear_bug_assignment(self.db, PROJECT, bug_id, REPORTER, {})[1],
            400)

        details, _ = get_bug(self.db, PROJECT, bug_id, REPORTER)
        self.assertEqual(details["assignee_id"], DEVELOPER)


if __name__ == "__main__":
    unittest.main()
