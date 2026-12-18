
"""Regression tests for the defects fixed in the shared application.

DEF-01: non-text optional fields in POST /projects/<id>/bugs caused HTTP 500.
INT-01: PATCH /projects/<id>/bugs/<id>/assignee with {} cleared the assignee.

Run from the repository root:
    python -m unittest tests.test_defect_fixes -v
"""

import sqlite3
import tempfile
import unittest
from pathlib import Path
import sys

sys.path.insert(
    0,
    str(Path(__file__).resolve().parents[1] / "src" / "bug_tracker")
)

import main


class DefectFixTestCase(unittest.TestCase):

    def setUp(self):
        self.temp_directory = tempfile.TemporaryDirectory()
        main.DATABASE_PATH = Path(self.temp_directory.name) / "defects.db"
        main.initialize_database()
        self.client = main.app.test_client()
        self.owner_id = self.register("Owner", "owner@test.example")
        self.headers = self.login("owner@test.example")
        self.project_id = self.client.post(
            "/projects", json={"name": "Defect Project"}, headers=self.headers
        ).get_json()["id"]

    def tearDown(self):
        self.temp_directory.cleanup()

    def register(self, name, email):
        return self.client.post(
            "/users",
            json={"name": name, "email": email, "password": "TestPass123"},
        ).get_json()["id"]

    def login(self, email):
        token = self.client.post(
            "/auth/login", json={"email": email, "password": "TestPass123"}
        ).get_json()["access_token"]
        return {"Authorization": "Bearer " + token}

    def bugs_url(self):
        return "/projects/" + str(self.project_id) + "/bugs"

    def create_bug(self, **extra):
        body = {"title": "Crash on save", "description": "App closes"}
        body.update(extra)
        return self.client.post(self.bugs_url(), json=body, headers=self.headers)

    def bug_count(self):
        connection = sqlite3.connect(main.DATABASE_PATH)
        try:
            return connection.execute("SELECT COUNT(*) FROM bugs").fetchone()[0]
        finally:
            connection.close()


class TestDef01OptionalFields(DefectFixTestCase):

    def test_non_text_optional_fields_are_rejected_with_400(self):
        fields = [
            "reproduction_steps",
            "expected_result",
            "actual_result",
            "environment"
        ]
        for field in fields:
            for value in (None, ["step"], {"a": 1}, 5, True):
                with self.subTest(field=field, value=value):
                    response = self.create_bug(**{field: value})
                    self.assertEqual(response.status_code, 400)
                    self.assertEqual(
                        response.get_json()["error"],
                        field + " must be text."
                    )
        self.assertEqual(self.bug_count(), 0)

    def test_text_optional_fields_are_stored_trimmed(self):
        response = self.create_bug(
            reproduction_steps="  1. Open\n2. Save  ",
            environment=" Windows 11 "
        )
        self.assertEqual(response.status_code, 201)
        bug_id = response.get_json()["id"]
        bug = self.client.get(
            self.bugs_url() + "/" + str(bug_id),
            headers=self.headers
        ).get_json()
        self.assertEqual(bug["reproduction_steps"], "1. Open\n2. Save")
        self.assertEqual(bug["environment"], "Windows 11")
        self.assertEqual(bug["expected_result"], "")

    def test_omitted_optional_fields_still_allowed(self):
        self.assertEqual(self.create_bug().status_code, 201)


class TestInt01AssigneeRequired(DefectFixTestCase):

    def setUp(self):
        super().setUp()
        self.bug_id = self.create_bug().get_json()["id"]
        self.assignee_url = (
            self.bugs_url() + "/" + str(self.bug_id) + "/assignee"
        )
        self.client.patch(
            self.assignee_url,
            json={"assignee_id": self.owner_id},
            headers=self.headers
        )

    def current_assignee(self):
        connection = sqlite3.connect(main.DATABASE_PATH)
        try:
            return connection.execute(
                "SELECT assignee_id FROM bugs WHERE id = ?",
                (self.bug_id,)
            ).fetchone()[0]
        finally:
            connection.close()

    def test_empty_body_is_rejected_and_assignee_kept(self):
        response = self.client.patch(
            self.assignee_url,
            json={},
            headers=self.headers
        )
        self.assertEqual(response.status_code, 400)
        self.assertIn(
            "assignee_id is required",
            response.get_json()["error"]
        )
        self.assertEqual(self.current_assignee(), self.owner_id)

    def test_other_keys_without_assignee_id_are_rejected(self):
        response = self.client.patch(
            self.assignee_url,
            json={"assignee": None},
            headers=self.headers
        )
        self.assertEqual(response.status_code, 400)
        self.assertEqual(self.current_assignee(), self.owner_id)

    def test_explicit_null_still_clears_assignee(self):
        response = self.client.patch(
            self.assignee_url,
            json={"assignee_id": None},
            headers=self.headers
        )
        self.assertEqual(response.status_code, 200)
        self.assertIsNone(self.current_assignee())

    def test_assigning_a_member_still_works(self):
        self.client.patch(
            self.assignee_url,
            json={"assignee_id": None},
            headers=self.headers
        )
        response = self.client.patch(
            self.assignee_url,
            json={"assignee_id": self.owner_id},
            headers=self.headers
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(self.current_assignee(), self.owner_id)


if __name__ == "__main__":
    unittest.main(verbosity=2)
