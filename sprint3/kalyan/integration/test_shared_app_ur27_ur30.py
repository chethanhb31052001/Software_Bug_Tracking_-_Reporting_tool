"""
Integration tests for UR27-UR30 through the shared Flask application.

These tests send real HTTP requests (Flask test client) to the shared
routes used by Kalyan's Sprint 3 user stories:

    PATCH /projects/<id>/bugs/<id>/assignee        (UR27, null assignee)
    GET   /projects/<id>/bugs/assigned-to-me       (UR28)
    POST  /projects/<id>/bugs/<id>/comments        (UR29)
    GET   /projects/<id>/bugs/<id>/comments        (UR30)

The shared main.py is not committed to the repository (finding T-01), so
its folder is taken from the BUG_TRACKER_APP_DIR environment variable, or
the repository root if main.py is placed there. When main.py cannot be
found, every test is skipped with that reason.

Run from the repository root:
    BUG_TRACKER_APP_DIR=path/to/folder/with/main.py \
    python -m unittest sprint3.kalyan.integration.test_shared_app_ur27_ur30 -v
"""

import os
import sys
import tempfile
import unittest
from pathlib import Path

APP_DIR = os.environ.get("BUG_TRACKER_APP_DIR", os.getcwd())
if APP_DIR not in sys.path:
    sys.path.insert(0, APP_DIR)

try:
    import main
except ImportError:
    main = None


@unittest.skipIf(main is None,
                 "shared main.py not found: set BUG_TRACKER_APP_DIR")
class SharedAppTestCase(unittest.TestCase):

    def setUp(self):
        self.temp_directory = tempfile.TemporaryDirectory()
        main.DATABASE_PATH = Path(self.temp_directory.name) / "s3.db"
        main.initialize_database()
        self.client = main.app.test_client()
        self.owner = self.sign_up("Owner", "owner@test.example")
        self.developer = self.sign_up("Developer", "dev@test.example")
        self.outsider = self.sign_up("Outsider", "out@test.example")
        self.project_id = self.client.post(
            "/projects", json={"name": "Integration"}, headers=self.owner
        ).get_json()["id"]
        self.client.post(
            "/projects/{}/members".format(self.project_id),
            json={"email": "dev@test.example"}, headers=self.owner)
        self.bug_id = self.client.post(
            self.url("bugs"),
            json={"title": "Login fails", "description": "No response."},
            headers=self.owner
        ).get_json()["id"]

    def tearDown(self):
        self.temp_directory.cleanup()

    def sign_up(self, name, email):
        self.client.post("/users", json={
            "name": name, "email": email, "password": "TestPass123"})
        token = self.client.post("/auth/login", json={
            "email": email, "password": "TestPass123"
        }).get_json()["access_token"]
        return {"Authorization": "Bearer " + token}

    def url(self, *parts):
        return "/projects/{}/{}".format(
            self.project_id, "/".join(str(part) for part in parts))

    def assign(self, body, headers=None, bug_id=None):
        return self.client.patch(
            self.url("bugs", bug_id or self.bug_id, "assignee"),
            json=body, headers=headers or self.owner)

    def developer_id(self):
        return self.client.get(
            "/users/me", headers=self.developer).get_json()["id"]


class TestSharedUR27ClearAssignment(SharedAppTestCase):

    def test_SA27_01_null_clears_assignment(self):
        self.assign({"assignee_id": self.developer_id()})

        response = self.assign({"assignee_id": None})

        self.assertEqual(response.status_code, 200)
        self.assertIsNone(response.get_json()["assignee_id"])

    def test_SA27_02_missing_bug_returns_not_found(self):
        self.assertEqual(
            self.assign({"assignee_id": None}, bug_id=999).status_code, 404)

    def test_SA27_03_non_member_cannot_clear(self):
        self.assertEqual(
            self.assign({"assignee_id": None},
                        headers=self.outsider).status_code, 403)

    @unittest.expectedFailure
    def test_SA27_04_empty_request_must_not_clear_assignment(self):
        """
        Known defect INT-01 (reported, not fixed here: main.py is a team
        file). The shared app reads a missing assignee_id as null, so an
        empty request body clears the assignment and returns 200. UR27
        requires the assignee to be set to null explicitly; Kalyan's
        module returns 400 for this request (test IT07).
        """
        self.assign({"assignee_id": self.developer_id()})

        response = self.assign({})

        self.assertEqual(response.status_code, 400)


class TestSharedUR28AssignedToMe(SharedAppTestCase):

    def test_SA28_01_lists_bugs_assigned_to_the_caller(self):
        self.assign({"assignee_id": self.developer_id()})

        response = self.client.get(
            self.url("bugs", "assigned-to-me"), headers=self.developer)

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            [bug["id"] for bug in response.get_json()["bugs"]],
            [self.bug_id])

    def test_SA28_02_empty_after_assignment_is_cleared(self):
        self.assign({"assignee_id": self.developer_id()})
        self.assign({"assignee_id": None})

        response = self.client.get(
            self.url("bugs", "assigned-to-me"), headers=self.developer)

        self.assertEqual(response.get_json()["bugs"], [])

    def test_SA28_03_non_member_cannot_view(self):
        response = self.client.get(
            self.url("bugs", "assigned-to-me"), headers=self.outsider)

        self.assertEqual(response.status_code, 403)


class TestSharedUR29UR30Comments(SharedAppTestCase):

    def comment(self, text, headers=None, bug_id=None):
        return self.client.post(
            self.url("bugs", bug_id or self.bug_id, "comments"),
            json={"comment_text": text}, headers=headers or self.developer)

    def comments(self, headers=None, bug_id=None):
        return self.client.get(
            self.url("bugs", bug_id or self.bug_id, "comments"),
            headers=headers or self.owner)

    def test_SA29_01_comment_is_saved_trimmed(self):
        response = self.comment("  Reproduced on Chrome.  ")

        self.assertEqual(response.status_code, 201)
        self.assertEqual(
            response.get_json()["comment_text"], "Reproduced on Chrome.")

    def test_SA29_02_blank_comment_is_rejected(self):
        self.assertEqual(self.comment("   ").status_code, 400)

    def test_SA29_03_non_member_cannot_comment(self):
        self.assertEqual(
            self.comment("Hello", headers=self.outsider).status_code, 403)

    def test_SA30_01_comments_listed_oldest_first(self):
        self.comment("First")
        self.comment("Second", headers=self.owner)

        response = self.comments()

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            [c["comment_text"] for c in response.get_json()["comments"]],
            ["First", "Second"])

    def test_SA30_02_missing_bug_returns_not_found(self):
        self.assertEqual(self.comments(bug_id=999).status_code, 404)

    def test_SA30_03_non_member_cannot_view(self):
        self.assertEqual(
            self.comments(headers=self.outsider).status_code, 403)


if __name__ == "__main__":
    unittest.main()
