import importlib
import unittest
import random
import string

from sprint3.vaishnavi.implementation import UR36_Implementation as ur36
from sprint3.vaishnavi.implementation import UR38_Implementation as ur38
from sprint3.vaishnavi.implementation import UR39_Implementation as ur39


class RandomSprint3Tests(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        # Start each test class with fresh in-memory databases, so that this
        # class and the other Sprint 3 test class can run in the same process
        # (defect INT-03: duplicate "valid-token" and a closed connection).
        importlib.reload(ur36)
        importlib.reload(ur39)
        ur36.create_token("valid-token", 1)
        ur36.create_token("expired-token", 2, -1)

        ur39.create_project(1, "Project A")
        ur39.create_project(2, "Project B")

        ur39.create_bug(1, 1, "Login error")
        ur39.create_bug(2, 2, "Payment error")

        ur39.add_comment(1, 1, "Bug confirmed")

    def setUp(self):
        self.rng = random.Random(42)

    def random_text(self):
        return ''.join(
            self.rng.choices(string.ascii_letters, k=12)
        )

    # UR38 - Random valid input

    def test_UR38_random_valid_input(self):
        for i in range(100):
            data = {
                "title": self.random_text(),
                "description": self.random_text(),
                "severity": self.rng.choice(
                    ["low", "medium", "high", "critical"]
                ),
                "priority": self.rng.choice(
                    ["low", "normal", "high", "urgent"]
                ),
                "environment": self.random_text()
            }

            with self.subTest(case=i):
                self.assertEqual(
                    ur38.validate_bug_input(data)[0], 200
                )

    # UR38 - Random invalid title

    def test_UR38_random_invalid_title(self):
        for i in range(100):
            data = {
                "title": self.rng.choice(
                    [None, 123, True, [], {}, ""]
                ),
                "description": self.random_text()
            }

            with self.subTest(case=i):
                self.assertEqual(
                    ur38.validate_bug_input(data)[0], 400
                )

    # UR38 - Random invalid description

    def test_UR38_random_invalid_description(self):
        for i in range(100):
            data = {
                "title": self.random_text(),
                "description": self.rng.choice(
                    [None, 123, False, [], {}, ""]
                )
            }

            with self.subTest(case=i):
                self.assertEqual(
                    ur38.validate_bug_input(data)[0], 400
                )

    # UR38 - Random invalid severity

    def test_UR38_random_invalid_severity(self):
        for i in range(100):
            data = {
                "title": self.random_text(),
                "description": self.random_text(),
                "severity": "invalid_" + self.random_text(),
                "priority": "normal"
            }

            with self.subTest(case=i):
                self.assertEqual(
                    ur38.validate_bug_input(data)[0], 400
                )

    # UR39 - Random valid project access

    def test_UR39_random_valid_project(self):
        for i in range(100):
            project_id = self.rng.choice([1, 2])

            with self.subTest(case=i):
                self.assertEqual(
                    ur39.get_bug(project_id, project_id)[0],
                    200
                )

    # UR39 - Random cross-project access

    def test_UR39_random_cross_project(self):
        for i in range(100):
            project_id = self.rng.choice([1, 2])
            bug_id = 3 - project_id

            with self.subTest(case=i):
                self.assertEqual(
                    ur39.get_bug(project_id, bug_id)[0],
                    404
                )

    # UR39 - Random nonexistent bug IDs

    def test_UR39_random_missing_bug(self):
        for i in range(100):
            bug_id = self.rng.randint(100, 10000)

            with self.subTest(case=i):
                self.assertEqual(
                    ur39.get_bug(1, bug_id)[0], 404
                )


if __name__ == "__main__":
    unittest.main()
