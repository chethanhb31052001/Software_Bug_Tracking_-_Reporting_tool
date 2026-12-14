"""
Checks the concolic exploration in concolic_sprint3.py: every feasible
path of each Sprint 3 function is reached, and each path ends with the
response that its path condition requires.

Run from the repository root:
    python -m unittest sprint3.kalyan.tests.test_concolic_sprint3 -v
"""

import unittest

from sprint3.kalyan.tests.concolic_sprint3 import TARGETS, explore


def outcome_signature(run):
    """(branch outcomes, HTTP status) for one explored path."""

    return (
        tuple(taken for _, _, taken in run["path"]),
        run["result"][1]
    )


# Expected paths, written from the code's path conditions: True means the
# `if` branch is taken (the function returns there).
EXPECTED = {
    "clear_bug_assignment (UR27)": {
        ((False, False, False, False, False), 200),
        ((True,), 400),
        ((False, True), 400),
        ((False, False, True), 400),
        ((False, False, False, True), 403),
        ((False, False, False, False, True), 404),
    },
    "list_assigned_bugs (UR28)": {
        ((False,), 200),
        ((True,), 403),
    },
    "add_bug_comment (UR29)": {
        ((False, False, False, False), 201),
        ((True,), 400),
        ((False, True), 400),
        ((False, False, True), 403),
        ((False, False, False, True), 404),
    },
    "list_bug_comments (UR30)": {
        ((False, False), 200),
        ((True,), 403),
        ((False, True), 404),
    },
}


class TestConcolicExploration(unittest.TestCase):

    def test_every_feasible_path_is_explored_with_correct_result(self):
        for name, function, builder, _ in TARGETS:
            with self.subTest(function=name):
                runs = explore(function, builder)
                self.assertEqual(
                    {outcome_signature(run) for run in runs},
                    EXPECTED[name]
                )

    def test_total_number_of_paths(self):
        total = sum(
            len(explore(function, builder))
            for _, function, builder, _ in TARGETS
        )
        self.assertEqual(total, 16)


if __name__ == "__main__":
    unittest.main()
