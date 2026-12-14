"""
Sprint 3 white-box tests for Kalyan's user stories.

Techniques:
- Path coverage: one test for every independent path through each
  function. Path IDs (for example CA-P1) match WHITE_BOX_TESTING.md and
  SYMBOLIC_EXECUTION.md; line numbers refer to the implementation files.
- Condition coverage: both parts of the compound decision in
  add_bug_comment() (line 29) are made true and false separately.
- Data-flow / state checks: error paths must not change the database.
- Parameterised SQL: input containing SQL is stored as plain text.

Run from the repository root:
    python -m unittest sprint3.kalyan.tests.test_white_box_sprint3 -v
"""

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
    MEMBER_ID,
    NON_MEMBER_ID,
    PROJECT_ID,
    create_test_database
)


class WhiteBoxTestCase(unittest.TestCase):

    def setUp(self):
        self.connection = create_test_database()

    def tearDown(self):
        self.connection.close()

    def database_snapshot(self):
        bugs = self.connection.execute(
            "SELECT id, assignee_id, updated_at FROM bugs ORDER BY id"
        ).fetchall()
        comments = self.connection.execute(
            "SELECT * FROM bug_comments ORDER BY id"
        ).fetchall()
        return [tuple(row) for row in bugs], [tuple(row) for row in comments]


class TestClearBugAssignmentPaths(WhiteBoxTestCase):
    """clear_bug_assignment(): 5 decisions (lines 15, 18, 21, 26, 34), 6 paths."""

    def run_path(self, data, user_id=MEMBER_ID, bug_id=1):
        return clear_bug_assignment(
            self.connection, PROJECT_ID, bug_id, user_id, data
        )

    def test_CA_P1_line15_true_not_a_dictionary(self):
        self.assertEqual(self.run_path([])[1], 400)

    def test_CA_P2_line18_true_key_missing(self):
        self.assertEqual(self.run_path({"other": None})[1], 400)

    def test_CA_P3_line21_true_value_not_null(self):
        result, status_code = self.run_path({"assignee_id": 2})

        self.assertEqual(status_code, 400)
        self.assertIn("null", result["error"])

    def test_CA_P4_line26_true_not_a_member(self):
        self.assertEqual(
            self.run_path({"assignee_id": None}, user_id=NON_MEMBER_ID)[1],
            403
        )

    def test_CA_P5_line34_true_bug_not_found(self):
        self.assertEqual(
            self.run_path({"assignee_id": None}, bug_id=999)[1], 404
        )

    def test_CA_P6_all_decisions_false_success(self):
        self.assertEqual(self.run_path({"assignee_id": None})[1], 200)

    def test_CA_error_paths_do_not_change_database(self):
        before = self.database_snapshot()
        for data, user_id, bug_id in (
            ([], MEMBER_ID, 1),
            ({}, MEMBER_ID, 1),
            ({"assignee_id": 2}, MEMBER_ID, 1),
            ({"assignee_id": None}, NON_MEMBER_ID, 1),
            ({"assignee_id": None}, MEMBER_ID, 999),
        ):
            self.run_path(data, user_id, bug_id)

        self.assertEqual(self.database_snapshot(), before)

    def test_CA_success_updates_only_the_requested_bug(self):
        before_bugs, _ = self.database_snapshot()

        self.run_path({"assignee_id": None}, bug_id=1)

        after_bugs, _ = self.database_snapshot()
        self.assertIsNone(after_bugs[0][1])
        self.assertEqual(after_bugs[1:], before_bugs[1:])


class TestListAssignedBugsPaths(WhiteBoxTestCase):
    """list_assigned_bugs(): 1 decision (line 63) and a list loop (line 77)."""

    def test_LA_P1_line63_true_not_a_member(self):
        self.assertEqual(
            list_assigned_bugs(self.connection, PROJECT_ID, NON_MEMBER_ID)[1],
            403
        )

    def test_LA_P2_member_with_zero_loop_iterations(self):
        self.connection.execute("UPDATE bugs SET assignee_id = NULL")

        result, status_code = list_assigned_bugs(
            self.connection, PROJECT_ID, MEMBER_ID
        )

        self.assertEqual((status_code, result["bugs"]), (200, []))

    def test_LA_P3_member_with_several_loop_iterations(self):
        self.connection.execute("UPDATE bugs SET assignee_id = ?", (MEMBER_ID,))

        result, _ = list_assigned_bugs(
            self.connection, PROJECT_ID, MEMBER_ID
        )

        self.assertEqual(len(result["bugs"]), 3)


class TestAddBugCommentPaths(WhiteBoxTestCase):
    """add_bug_comment(): 4 decisions (lines 24, 29, 34, 37), 5 paths."""

    def run_path(self, data, user_id=MEMBER_ID, bug_id=1):
        return add_bug_comment(
            self.connection, PROJECT_ID, bug_id, user_id, data
        )

    def test_AC_P1_line24_true_not_a_dictionary(self):
        self.assertEqual(self.run_path(None)[1], 400)

    def test_AC_P2a_line29_first_condition_true_not_text(self):
        self.assertEqual(self.run_path({"comment_text": 42})[1], 400)

    def test_AC_P2b_line29_second_condition_true_blank_text(self):
        self.assertEqual(self.run_path({"comment_text": "   "})[1], 400)

    def test_AC_P3_line34_true_not_a_member(self):
        self.assertEqual(
            self.run_path({"comment_text": "Note"}, user_id=NON_MEMBER_ID)[1],
            403
        )

    def test_AC_P4_line37_true_bug_not_found(self):
        self.assertEqual(
            self.run_path({"comment_text": "Note"}, bug_id=999)[1], 404
        )

    def test_AC_P5_all_decisions_false_success(self):
        self.assertEqual(self.run_path({"comment_text": "Note"})[1], 201)

    def test_AC_error_paths_do_not_insert_comments(self):
        for data, user_id, bug_id in (
            (None, MEMBER_ID, 1),
            ({"comment_text": 42}, MEMBER_ID, 1),
            ({"comment_text": "   "}, MEMBER_ID, 1),
            ({"comment_text": "Note"}, NON_MEMBER_ID, 1),
            ({"comment_text": "Note"}, MEMBER_ID, 999),
        ):
            self.run_path(data, user_id, bug_id)

        self.assertEqual(self.database_snapshot()[1], [])

    def test_AC_sql_text_is_stored_as_plain_text(self):
        text = "'); DROP TABLE bug_comments; --"

        result, status_code = self.run_path({"comment_text": text})

        self.assertEqual(status_code, 201)
        stored = self.connection.execute(
            "SELECT comment_text FROM bug_comments WHERE id = ?",
            (result["id"],)
        ).fetchone()[0]
        self.assertEqual(stored, text)


class TestListBugCommentsPaths(WhiteBoxTestCase):
    """list_bug_comments(): 2 decisions (lines 65, 68) and a list loop (line 81)."""

    def test_LC_P1_line65_true_not_a_member(self):
        self.assertEqual(
            list_bug_comments(self.connection, PROJECT_ID, 1, NON_MEMBER_ID)[1],
            403
        )

    def test_LC_P2_line68_true_bug_not_found(self):
        self.assertEqual(
            list_bug_comments(self.connection, PROJECT_ID, 999, MEMBER_ID)[1],
            404
        )

    def test_LC_P3_zero_loop_iterations(self):
        result, status_code = list_bug_comments(
            self.connection, PROJECT_ID, 1, MEMBER_ID
        )

        self.assertEqual((status_code, result["comments"]), (200, []))

    def test_LC_P4_several_loop_iterations(self):
        for text in ("One", "Two", "Three"):
            add_bug_comment(
                self.connection, PROJECT_ID, 1, MEMBER_ID,
                {"comment_text": text}
            )

        result, _ = list_bug_comments(
            self.connection, PROJECT_ID, 1, MEMBER_ID
        )

        self.assertEqual(
            [c["comment_text"] for c in result["comments"]],
            ["One", "Two", "Three"]
        )


if __name__ == "__main__":
    unittest.main()
