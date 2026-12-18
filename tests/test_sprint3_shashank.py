"""Regression and acceptance tests for Shashank's Sprint 3 stories UR31/34/40."""
import sqlite3
import tempfile
import unittest
from pathlib import Path

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src" / "bug_tracker"))

import main


class ShashankSprint3Tests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        main.DATABASE_PATH = Path(self.temp_dir.name) / "sprint3_test.db"
        main.initialize_database()
        self.client = main.app.test_client()
        self.client.post("/users", json={
            "name": "Project Member", "email": "member@example.test",
            "password": "MemberPass123"
        })
        self.member_headers = self._login("member@example.test", "MemberPass123")
        project = self.client.post("/projects", json={"name": "Sprint 3 Project"}, headers=self.member_headers)
        self.project_id = project.get_json()["id"]

    def tearDown(self):
        self.temp_dir.cleanup()

    def _login(self, email, password):
        response = self.client.post("/auth/login", json={"email": email, "password": password})
        self.assertEqual(response.status_code, 200)
        return {"Authorization": "Bearer " + response.get_json()["access_token"]}

    def _make_admin(self):
        connection = sqlite3.connect(main.DATABASE_PATH)
        connection.execute("UPDATE users SET role = 'administrator' WHERE email = ?", ("member@example.test",))
        connection.commit()
        connection.close()
        return self._login("member@example.test", "MemberPass123")

    def _create_bug(self, title, description, severity="medium"):
        return self.client.post(
            f"/projects/{self.project_id}/bugs",
            json={"title": title, "description": description, "severity": severity},
            headers=self.member_headers,
        )

    # UR31 — Search bug titles and descriptions.
    def test_ur31_search_matches_title_case_insensitively(self):
        self._create_bug("Payment Gateway Timeout", "Checkout fails after payment.")
        response = self.client.get(
            f"/projects/{self.project_id}/bugs/search?q=PAYMENT",
            headers=self.member_headers,
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.get_json()["bugs"]), 1)

    def test_ur31_search_matches_description(self):
        self._create_bug("Checkout issue", "Gateway returns a timeout response.")
        response = self.client.get(
            f"/projects/{self.project_id}/bugs/search?q=timeout",
            headers=self.member_headers,
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json()["bugs"][0]["title"], "Checkout issue")

    def test_ur31_search_treats_wildcards_as_literal_text(self):
        self._create_bug("100% CPU usage", "CPU rises during import.")
        response = self.client.get(
            f"/projects/{self.project_id}/bugs/search?q=%25",
            headers=self.member_headers,
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.get_json()["bugs"]), 1)

    def test_ur31_search_requires_project_membership(self):
        response = self.client.get(f"/projects/{self.project_id}/bugs/search?q=bug")
        self.assertEqual(response.status_code, 401)

    # UR34 — Summary counts include zero-valued categories.
    def test_ur34_empty_project_returns_zero_counts_for_every_category(self):
        response = self.client.get(
            f"/projects/{self.project_id}/reports/summary", headers=self.member_headers
        )
        self.assertEqual(response.status_code, 200)
        body = response.get_json()
        self.assertEqual(body["total_bugs"], 0)
        self.assertEqual(body["by_status"], {"new": 0, "in_progress": 0, "resolved": 0, "closed": 0})
        self.assertEqual(body["by_severity"], {"low": 0, "medium": 0, "high": 0, "critical": 0})

    def test_ur34_summary_counts_bugs_by_status_and_severity(self):
        bug = self._create_bug("Critical login failure", "Login is unavailable.", "critical").get_json()
        self.client.patch(
            f"/projects/{self.project_id}/bugs/{bug['id']}/status",
            json={"status": "in_progress"}, headers=self.member_headers,
        )
        body = self.client.get(
            f"/projects/{self.project_id}/reports/summary", headers=self.member_headers
        ).get_json()
        self.assertEqual(body["total_bugs"], 1)
        self.assertEqual(body["by_status"]["in_progress"], 1)
        self.assertEqual(body["by_severity"]["critical"], 1)

    # UR40 — Account administration is restricted to administrators.
    def test_ur40_regular_user_cannot_list_accounts(self):
        response = self.client.get("/admin/users", headers=self.member_headers)
        self.assertEqual(response.status_code, 403)

    def test_ur40_unauthenticated_user_cannot_list_accounts(self):
        self.assertEqual(self.client.get("/admin/users").status_code, 401)

    def test_ur40_admin_can_create_update_and_deactivate_user(self):
        admin_headers = self._make_admin()
        created = self.client.post("/admin/users", json={
            "name": "New Developer", "email": "dev@example.test",
            "password": "DeveloperPass123", "role": "developer"
        }, headers=admin_headers)
        self.assertEqual(created.status_code, 201)
        user_id = created.get_json()["id"]
        updated = self.client.patch(f"/admin/users/{user_id}", json={
            "role": "project_manager", "name": "Updated Developer"
        }, headers=admin_headers)
        self.assertEqual(updated.status_code, 200)
        self.assertEqual(updated.get_json()["role"], "project_manager")
        deactivated = self.client.patch(f"/admin/users/{user_id}", json={
            "is_active": False
        }, headers=admin_headers)
        self.assertEqual(deactivated.status_code, 200)
        login = self.client.post("/auth/login", json={
            "email": "dev@example.test", "password": "DeveloperPass123"
        })
        self.assertEqual(login.status_code, 401)

    def test_ur40_admin_cannot_demote_the_last_active_admin(self):
        admin_headers = self._make_admin()
        response = self.client.patch("/admin/users/1", json={"role": "reporter"}, headers=admin_headers)
        self.assertEqual(response.status_code, 400)

    def test_ur40_invalid_role_is_rejected(self):
        admin_headers = self._make_admin()
        response = self.client.post("/admin/users", json={
            "name": "Invalid Role", "email": "invalid@example.test",
            "password": "DeveloperPass123", "role": "superuser"
        }, headers=admin_headers)
        self.assertEqual(response.status_code, 400)


if __name__ == "__main__":
    unittest.main()
