"""
Sprint 3 black-box specification-based tests for Kalyan's user stories.

Each test is derived from the acceptance criteria in
sprint3/kalyan/user_stories/SPRINT3_USER_STORIES.md using equivalence
partitioning (EP) and boundary value analysis (BVA). The test IDs match
sprint3/kalyan/tests/SPRINT3_TEST_CASES.md.

Run from the repository root:
    python -m unittest sprint3.kalyan.tests.test_sprint3 -v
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
    OTHER_PROJECT_ID,
    PROJECT_ID,
    SECOND_MEMBER_ID,
    create_test_database
)


class Sprint3TestCase(unittest.TestCase):

    def setUp(self):
        self.connection = create_test_database()

    def tearDown(self):
        self.connection.close()

    def assignee_of(self, bug_id):
        return self.connection.execute(
            "SELECT assignee_id FROM bugs WHERE id = ?", (bug_id,)
        ).fetchone()["assignee_id"]

    def comment_count(self):
        return self.connection.execute(
            "SELECT COUNT(*) FROM bug_comments"
        ).fetchone()[0]


class TestUR27ClearBugAssignment(Sprint3TestCase):
    """UR27 - Clear a Bug Assignment."""

    def clear(self, bug_id=1, user_id=MEMBER_ID, data=None,
              project_id=PROJECT_ID):
        if data is None:
            data = {"assignee_id": None}
        return clear_bug_assignment(
            self.connection, project_id, bug_id, user_id, data
        )

    def test_TC27_01_assigned_bug_is_cleared(self):
        result, status_code = self.clear()

        self.assertEqual(status_code, 200)
        self.assertIsNone(result["assignee_id"])
        self.assertEqual(result["previous_assignee_id"], SECOND_MEMBER_ID)
        self.assertIsNone(self.assignee_of(1))

    def test_TC27_02_clearing_unassigned_bug_is_accepted(self):
        result, status_code = self.clear(bug_id=3)

        self.assertEqual(status_code, 200)
        self.assertIsNone(result["previous_assignee_id"])

    def test_TC27_03_non_null_assignee_values_are_rejected(self):
        for value in (2, 0, "", "null", False, [], {}):
            with self.subTest(value=value):
                _, status_code = self.clear(data={"assignee_id": value})
                self.assertEqual(status_code, 400)
        self.assertEqual(self.assignee_of(1), SECOND_MEMBER_ID)

    def test_TC27_04_missing_assignee_field_is_rejected(self):
        _, status_code = self.clear(data={})

        self.assertEqual(status_code, 400)

    def test_TC27_05_non_dictionary_request_is_rejected(self):
        for data in ([None], "assignee_id", 5):
            with self.subTest(data=data):
                _, status_code = self.clear(data=data)
                self.assertEqual(status_code, 400)

    def test_TC27_06_non_member_cannot_clear(self):
        _, status_code = self.clear(user_id=NON_MEMBER_ID)

        self.assertEqual(status_code, 403)
        self.assertEqual(self.assignee_of(1), SECOND_MEMBER_ID)

    def test_TC27_07_missing_bug_returns_not_found(self):
        _, status_code = self.clear(bug_id=999)

        self.assertEqual(status_code, 404)

    def test_TC27_08_bug_in_other_project_is_not_changed(self):
        _, status_code = self.clear(bug_id=4)

        self.assertEqual(status_code, 404)
        self.assertEqual(self.assignee_of(4), NON_MEMBER_ID)


class TestUR28ViewAssignedBugs(Sprint3TestCase):
    """UR28 - View Bugs Assigned to Me."""

    def test_TC28_01_lists_only_my_assigned_bugs(self):
        result, status_code = list_assigned_bugs(
            self.connection, PROJECT_ID, MEMBER_ID
        )

        self.assertEqual(status_code, 200)
        self.assertEqual([bug["id"] for bug in result["bugs"]], [2])

    def test_TC28_02_empty_list_when_none_assigned(self):
        clear_bug_assignment(
            self.connection, PROJECT_ID, 1, MEMBER_ID, {"assignee_id": None}
        )

        result, status_code = list_assigned_bugs(
            self.connection, PROJECT_ID, SECOND_MEMBER_ID
        )

        self.assertEqual(status_code, 200)
        self.assertEqual(result["bugs"], [])

    def test_TC28_03_bugs_in_other_projects_are_not_listed(self):
        result, _ = list_assigned_bugs(
            self.connection, OTHER_PROJECT_ID, NON_MEMBER_ID
        )

        self.assertEqual([bug["id"] for bug in result["bugs"]], [4])

    def test_TC28_04_several_bugs_are_listed_in_id_order(self):
        for bug_id in (3, 1):
            self.connection.execute(
                "UPDATE bugs SET assignee_id = ? WHERE id = ?",
                (MEMBER_ID, bug_id)
            )

        result, _ = list_assigned_bugs(
            self.connection, PROJECT_ID, MEMBER_ID
        )

        self.assertEqual([bug["id"] for bug in result["bugs"]], [1, 2, 3])

    def test_TC28_05_response_contains_bug_fields(self):
        result, _ = list_assigned_bugs(
            self.connection, PROJECT_ID, MEMBER_ID
        )

        self.assertEqual(
            set(result["bugs"][0]),
            {"id", "title", "description", "severity", "priority",
             "status", "reporter_id", "assignee_id", "created_at",
             "updated_at"}
        )

    def test_TC28_06_non_member_cannot_view(self):
        _, status_code = list_assigned_bugs(
            self.connection, PROJECT_ID, NON_MEMBER_ID
        )

        self.assertEqual(status_code, 403)


class TestUR29AddBugComment(Sprint3TestCase):
    """UR29 - Add a Comment to a Bug."""

    def add(self, text="I can reproduce this.", bug_id=1,
            user_id=MEMBER_ID, data=None):
        if data is None:
            data = {"comment_text": text}
        return add_bug_comment(
            self.connection, PROJECT_ID, bug_id, user_id, data
        )

    def test_TC29_01_member_adds_comment(self):
        result, status_code = self.add()

        self.assertEqual(status_code, 201)
        self.assertEqual(result["bug_id"], 1)
        self.assertEqual(result["user_id"], MEMBER_ID)
        self.assertEqual(result["comment_text"], "I can reproduce this.")
        self.assertEqual(self.comment_count(), 1)

    def test_TC29_02_surrounding_spaces_are_removed(self):
        result, _ = self.add(text="  Fixed in build 12.  \n")

        self.assertEqual(result["comment_text"], "Fixed in build 12.")

    def test_TC29_03_single_character_comment_is_accepted(self):
        _, status_code = self.add(text="x")

        self.assertEqual(status_code, 201)

    def test_TC29_04_empty_or_blank_comment_is_rejected(self):
        for text in ("", " ", "\t\n  "):
            with self.subTest(text=text):
                _, status_code = self.add(text=text)
                self.assertEqual(status_code, 400)
        self.assertEqual(self.comment_count(), 0)

    def test_TC29_05_non_text_comment_is_rejected(self):
        for text in (None, 5, 1.5, True, ["note"], {"text": "note"}):
            with self.subTest(text=text):
                _, status_code = self.add(text=text)
                self.assertEqual(status_code, 400)

    def test_TC29_06_missing_comment_field_is_rejected(self):
        _, status_code = self.add(data={})

        self.assertEqual(status_code, 400)

    def test_TC29_07_non_dictionary_request_is_rejected(self):
        _, status_code = self.add(data="I can reproduce this.")

        self.assertEqual(status_code, 400)

    def test_TC29_08_non_member_cannot_comment(self):
        _, status_code = self.add(user_id=NON_MEMBER_ID)

        self.assertEqual(status_code, 403)
        self.assertEqual(self.comment_count(), 0)

    def test_TC29_09_missing_bug_returns_not_found(self):
        _, status_code = self.add(bug_id=999)

        self.assertEqual(status_code, 404)

    def test_TC29_10_bug_in_other_project_returns_not_found(self):
        _, status_code = self.add(bug_id=4)

        self.assertEqual(status_code, 404)
        self.assertEqual(self.comment_count(), 0)


class TestUR30ViewBugComments(Sprint3TestCase):
    """UR30 - View Bug Comments."""

    def add(self, text, bug_id=1, user_id=MEMBER_ID):
        add_bug_comment(
            self.connection, PROJECT_ID, bug_id, user_id,
            {"comment_text": text}
        )

    def test_TC30_01_comments_listed_oldest_first(self):
        self.add("First note")
        self.add("Second note", user_id=SECOND_MEMBER_ID)

        result, status_code = list_bug_comments(
            self.connection, PROJECT_ID, 1, MEMBER_ID
        )

        self.assertEqual(status_code, 200)
        self.assertEqual(
            [(c["comment_text"], c["user_id"]) for c in result["comments"]],
            [("First note", MEMBER_ID), ("Second note", SECOND_MEMBER_ID)]
        )

    def test_TC30_02_empty_list_when_no_comments(self):
        result, status_code = list_bug_comments(
            self.connection, PROJECT_ID, 1, MEMBER_ID
        )

        self.assertEqual(status_code, 200)
        self.assertEqual(result["comments"], [])

    def test_TC30_03_only_this_bugs_comments_are_listed(self):
        self.add("On bug 1", bug_id=1)
        self.add("On bug 2", bug_id=2)

        result, _ = list_bug_comments(
            self.connection, PROJECT_ID, 2, MEMBER_ID
        )

        self.assertEqual(
            [c["comment_text"] for c in result["comments"]], ["On bug 2"]
        )

    def test_TC30_04_response_contains_comment_fields(self):
        self.add("Field check")

        result, _ = list_bug_comments(
            self.connection, PROJECT_ID, 1, SECOND_MEMBER_ID
        )

        self.assertEqual(
            set(result["comments"][0]),
            {"id", "bug_id", "user_id", "comment_text", "created_at"}
        )

    def test_TC30_05_non_member_cannot_view(self):
        _, status_code = list_bug_comments(
            self.connection, PROJECT_ID, 1, NON_MEMBER_ID
        )

        self.assertEqual(status_code, 403)

    def test_TC30_06_missing_bug_returns_not_found(self):
        _, status_code = list_bug_comments(
            self.connection, PROJECT_ID, 999, MEMBER_ID
        )

        self.assertEqual(status_code, 404)

    def test_TC30_07_bug_in_other_project_returns_not_found(self):
        _, status_code = list_bug_comments(
            self.connection, PROJECT_ID, 4, MEMBER_ID
        )

        self.assertEqual(status_code, 404)


if __name__ == "__main__":
    unittest.main()
