"""
Sprint 3 black-box random-based tests for Kalyan's user stories.

Inputs are generated with a fixed seed (random.Random(2026)) so every run
uses the same inputs and the results can be repeated. Each generated
input is checked against the expected result worked out independently
from the acceptance criteria (the test oracle).

Run from the repository root:
    python -m unittest sprint3.kalyan.tests.test_random_sprint3 -v
"""

import random
import string
import unittest

from sprint3.kalyan.implementation.assignment_tracking import (
    clear_bug_assignment,
    list_assigned_bugs
)
from sprint3.kalyan.implementation.bug_comments import (
    add_bug_comment,
    list_bug_comments
)
from sprint3.kalyan.tests.sprint3_test_database import (
    PROJECT_ID,
    create_test_database
)

SEED = 2026
RUNS = 200
USER_IDS = (1, 2, 3, 99)
PROJECT_IDS = (1, 2, 99)
BUG_IDS = (1, 2, 3, 4, 99)
MEMBERS = {1: {1, 2}, 2: {3}}
BUG_PROJECT = {1: 1, 2: 1, 3: 1, 4: 2}


def is_member(project_id, user_id):
    return user_id in MEMBERS.get(project_id, set())


def bug_in_project(project_id, bug_id):
    return BUG_PROJECT.get(bug_id) == project_id


class RandomTestCase(unittest.TestCase):

    def setUp(self):
        self.rng = random.Random(SEED)

    def random_text(self, max_length=40):
        characters = string.ascii_letters + string.digits + " .,!?\t\n"
        length = self.rng.randint(0, max_length)
        return "".join(self.rng.choice(characters) for _ in range(length))

    def random_value(self):
        """A random value of a random JSON-like type."""

        choice = self.rng.randint(0, 6)
        if choice == 0:
            return None
        if choice == 1:
            return self.rng.randint(-5, 100)
        if choice == 2:
            return self.random_text()
        if choice == 3:
            return self.rng.choice([True, False])
        if choice == 4:
            return self.rng.random() * 10
        if choice == 5:
            return [self.random_text(5)]
        return {"value": self.random_text(5)}


class TestRandomUR27ClearAssignment(RandomTestCase):

    def test_random_clear_requests_match_oracle(self):
        for run in range(RUNS):
            connection = create_test_database()
            project_id = self.rng.choice(PROJECT_IDS)
            bug_id = self.rng.choice(BUG_IDS)
            user_id = self.rng.choice(USER_IDS)
            shape = self.rng.randint(0, 3)
            if shape == 0:
                data = {"assignee_id": None}
            elif shape == 1:
                data = {"assignee_id": self.random_value()}
            elif shape == 2:
                data = {}
            else:
                data = self.random_value()

            if not isinstance(data, dict) or "assignee_id" not in data:
                expected = 400
            elif data["assignee_id"] is not None:
                expected = 400
            elif not is_member(project_id, user_id):
                expected = 403
            elif not bug_in_project(project_id, bug_id):
                expected = 404
            else:
                expected = 200

            with self.subTest(run=run, data=data):
                _, status_code = clear_bug_assignment(
                    connection, project_id, bug_id, user_id, data
                )
                self.assertEqual(status_code, expected)
                if expected == 200:
                    assignee = connection.execute(
                        "SELECT assignee_id FROM bugs WHERE id = ?",
                        (bug_id,)
                    ).fetchone()[0]
                    self.assertIsNone(assignee)
            connection.close()


class TestRandomUR28AssignedBugs(RandomTestCase):

    def test_random_assignments_are_listed_correctly(self):
        for run in range(RUNS):
            connection = create_test_database()
            assignments = {
                bug_id: self.rng.choice((None, 1, 2))
                for bug_id in (1, 2, 3)
            }
            for bug_id, assignee in assignments.items():
                connection.execute(
                    "UPDATE bugs SET assignee_id = ? WHERE id = ?",
                    (assignee, bug_id)
                )
            user_id = self.rng.choice(USER_IDS)

            with self.subTest(run=run, assignments=assignments,
                              user_id=user_id):
                result, status_code = list_assigned_bugs(
                    connection, PROJECT_ID, user_id
                )
                if is_member(PROJECT_ID, user_id):
                    expected_ids = sorted(
                        bug_id for bug_id, assignee in assignments.items()
                        if assignee == user_id
                    )
                    self.assertEqual(status_code, 200)
                    self.assertEqual(
                        [bug["id"] for bug in result["bugs"]], expected_ids
                    )
                else:
                    self.assertEqual(status_code, 403)
            connection.close()


class TestRandomUR29AddComment(RandomTestCase):

    def test_random_comment_text_matches_oracle(self):
        connection = create_test_database()
        saved = 0
        for run in range(RUNS):
            text = (self.random_text() if self.rng.random() < 0.8
                    else self.random_value())
            user_id = self.rng.choice(USER_IDS)
            bug_id = self.rng.choice(BUG_IDS)

            if not isinstance(text, str) or not text.strip():
                expected = 400
            elif not is_member(PROJECT_ID, user_id):
                expected = 403
            elif not bug_in_project(PROJECT_ID, bug_id):
                expected = 404
            else:
                expected = 201

            with self.subTest(run=run, text=text):
                result, status_code = add_bug_comment(
                    connection, PROJECT_ID, bug_id, user_id,
                    {"comment_text": text}
                )
                self.assertEqual(status_code, expected)
                if expected == 201:
                    saved += 1
                    self.assertEqual(result["comment_text"], text.strip())

        stored = connection.execute(
            "SELECT COUNT(*) FROM bug_comments"
        ).fetchone()[0]
        self.assertEqual(stored, saved)
        connection.close()


class TestRandomUR30ViewComments(RandomTestCase):

    def test_random_comment_sequences_are_listed_in_order(self):
        for run in range(50):
            connection = create_test_database()
            expected = {1: [], 2: [], 3: []}
            for _ in range(self.rng.randint(0, 10)):
                bug_id = self.rng.choice((1, 2, 3))
                text = self.random_text() + "x"
                add_bug_comment(
                    connection, PROJECT_ID, bug_id,
                    self.rng.choice((1, 2)), {"comment_text": text}
                )
                expected[bug_id].append(text.strip())

            with self.subTest(run=run):
                for bug_id, texts in expected.items():
                    result, status_code = list_bug_comments(
                        connection, PROJECT_ID, bug_id, 1
                    )
                    self.assertEqual(status_code, 200)
                    self.assertEqual(
                        [c["comment_text"] for c in result["comments"]],
                        texts
                    )
            connection.close()


if __name__ == "__main__":
    unittest.main()
