"""Team acceptance tests for every Sprint 1 and Sprint 2 user requirement.

Issue S2-19 (#37): consolidate testing evidence for all four members.
Each test class checks the acceptance criteria of one user requirement
(USER_REQUIREMENTS.md) against the shared Flask application in main.py.

Run from the repository root (main.py is in src/bug_tracker/):
    python -m unittest sprint2.kalyan.team_testing.test_team_acceptance -v
"""
import hashlib
import sqlite3
import sys
import tempfile
import unittest
from pathlib import Path

APP_DIR = str(Path(__file__).resolve().parents[3] / "src" / "bug_tracker")
if APP_DIR not in sys.path:
    sys.path.insert(0, APP_DIR)

import main  # noqa: E402


class ApiTestCase(unittest.TestCase):
    """Shared fixture: one registered user who owns one project."""

    def setUp(self):
        self.temp_directory = tempfile.TemporaryDirectory()
        main.DATABASE_PATH = Path(self.temp_directory.name) / "team.db"
        main.initialize_database()
        self.client = main.app.test_client()
        self.owner_id = self.register("Owner", "owner@test.example")["id"]
        self.owner = self.login("owner@test.example")
        self.project_id = self.create_project("Team Project", self.owner)["id"]

    def tearDown(self):
        self.temp_directory.cleanup()

    # ---- helpers -------------------------------------------------------
    def register(self, name, email, password="TestPass123"):
        return self.client.post(
            "/users",
            json={"name": name, "email": email, "password": password},
        ).get_json()

    def login(self, email, password="TestPass123"):
        token = self.client.post(
            "/auth/login", json={"email": email, "password": password}
        ).get_json()["access_token"]
        return {"Authorization": "Bearer " + token}

    def create_project(self, name, headers):
        return self.client.post(
            "/projects", json={"name": name}, headers=headers
        ).get_json()

    def outsider(self):
        """A registered, logged-in user who is not a project member."""
        user_id = self.register("Outsider", "outsider@test.example")["id"]
        return user_id, self.login("outsider@test.example")

    def member(self):
        """A second user added to the fixture project."""
        user_id = self.register("Member", "member@test.example")["id"]
        self.client.post(
            "/projects/{}/members".format(self.project_id),
            json={"email": "member@test.example"},
            headers=self.owner,
        )
        return user_id, self.login("member@test.example")

    def bugs_url(self, project_id=None):
        return "/projects/{}/bugs".format(project_id or self.project_id)

    def create_bug(self, title="A bug", headers=None, project_id=None, **extra):
        body = {"title": title, "description": "Bug description."}
        body.update(extra)
        return self.client.post(
            self.bugs_url(project_id), json=body, headers=headers or self.owner
        )

    def set_status(self, bug_id, status):
        return self.client.patch(
            "{}/{}/status".format(self.bugs_url(), bug_id),
            json={"status": status},
            headers=self.owner,
        )

    def query(self, sql, params=()):
        connection = sqlite3.connect(main.DATABASE_PATH)
        try:
            return connection.execute(sql, params).fetchall()
        finally:
            connection.close()


# ======================= Sprint 1 =========================================

class UR01RegisterAccount(ApiTestCase):  # Chethan
    def test_valid_registration_creates_account(self):
        response = self.client.post(
            "/users",
            json={"name": " Alex ", "email": "ALEX@Test.Example",
                  "password": "TestPass123"},
        )
        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.get_json()["name"], "Alex")
        self.assertEqual(response.get_json()["email"], "alex@test.example")

    def test_invalid_input_is_rejected(self):
        cases = [
            {"name": "   ", "email": "a@test.example", "password": "TestPass123"},
            {"name": "Alex", "email": "no-at-sign", "password": "TestPass123"},
            {"name": "Alex", "email": "a@test.example", "password": "short"},
            {"name": 5, "email": "a@test.example", "password": "TestPass123"},
        ]
        for body in cases:
            with self.subTest(body=body):
                self.assertEqual(
                    self.client.post("/users", json=body).status_code, 400)

    def test_used_email_is_rejected_case_insensitively(self):
        response = self.client.post(
            "/users",
            json={"name": "Copy", "email": "OWNER@test.example",
                  "password": "TestPass123"},
        )
        self.assertEqual(response.status_code, 409)


class UR02SignIn(ApiTestCase):  # Shashank
    def test_valid_credentials_return_token(self):
        response = self.client.post(
            "/auth/login",
            json={"email": "owner@test.example", "password": "TestPass123"},
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json()["token_type"], "Bearer")
        self.assertTrue(response.get_json()["access_token"])

    def test_invalid_credentials_are_rejected(self):
        for body in (
            {"email": "owner@test.example", "password": "WrongPass123"},
            {"email": "nobody@test.example", "password": "TestPass123"},
        ):
            with self.subTest(body=body):
                self.assertEqual(
                    self.client.post("/auth/login", json=body).status_code, 401)


class UR03SignOut(ApiTestCase):  # Vaishnavi
    def test_valid_token_is_revoked(self):
        self.assertEqual(
            self.client.post("/auth/logout", headers=self.owner).status_code, 200)
        self.assertEqual(
            self.client.get("/users/me", headers=self.owner).status_code, 401)

    def test_already_revoked_token_is_rejected(self):
        self.client.post("/auth/logout", headers=self.owner)
        self.assertEqual(
            self.client.post("/auth/logout", headers=self.owner).status_code, 401)

    def test_unknown_token_is_rejected(self):
        response = self.client.post(
            "/auth/logout", headers={"Authorization": "Bearer unknown"})
        self.assertEqual(response.status_code, 401)


class UR04ViewProfile(ApiTestCase):  # Chethan
    def test_profile_is_returned(self):
        response = self.client.get("/users/me", headers=self.owner)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json()["email"], "owner@test.example")
        self.assertNotIn("password_hash", response.get_json())

    def test_unauthenticated_request_is_rejected(self):
        self.assertEqual(self.client.get("/users/me").status_code, 401)


class UR05UpdateProfileName(ApiTestCase):  # Chethan
    def test_non_empty_name_is_saved(self):
        self.client.patch("/users/me", json={"name": "Renamed"},
                          headers=self.owner)
        profile = self.client.get("/users/me", headers=self.owner).get_json()
        self.assertEqual(profile["name"], "Renamed")

    def test_blank_or_non_text_name_is_rejected(self):
        for name in ("   ", 42, None):
            with self.subTest(name=name):
                response = self.client.patch(
                    "/users/me", json={"name": name}, headers=self.owner)
                self.assertEqual(response.status_code, 400)


class UR07CreateProject(ApiTestCase):  # Vaishnavi
    def test_creator_becomes_member(self):
        response = self.client.post(
            "/projects", json={"name": "New Project"}, headers=self.owner)
        self.assertEqual(response.status_code, 201)
        rows = self.query(
            "SELECT user_id FROM project_members WHERE project_id = ?",
            (response.get_json()["id"],))
        self.assertEqual(rows, [(self.owner_id,)])

    def test_duplicate_name_is_rejected(self):
        response = self.client.post(
            "/projects", json={"name": "Team Project"}, headers=self.owner)
        self.assertEqual(response.status_code, 409)


class UR08ViewProject(ApiTestCase):  # Shashank
    def test_member_can_view_project(self):
        response = self.client.get(
            "/projects/{}".format(self.project_id), headers=self.owner)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json()["name"], "Team Project")

    def test_non_member_is_rejected(self):
        _, outsider = self.outsider()
        response = self.client.get(
            "/projects/{}".format(self.project_id), headers=outsider)
        self.assertEqual(response.status_code, 403)

    def test_unknown_project_is_rejected(self):
        response = self.client.get("/projects/999", headers=self.owner)
        self.assertEqual(response.status_code, 404)


class UR11AddProjectMember(ApiTestCase):  # Shashank
    def test_creator_can_add_existing_non_member(self):
        self.register("New", "new@test.example")
        response = self.client.post(
            "/projects/{}/members".format(self.project_id),
            json={"email": "new@test.example"}, headers=self.owner)
        self.assertEqual(response.status_code, 201)

    def test_unknown_user_and_duplicate_membership_are_rejected(self):
        url = "/projects/{}/members".format(self.project_id)
        unknown = self.client.post(
            url, json={"email": "ghost@test.example"}, headers=self.owner)
        duplicate = self.client.post(
            url, json={"email": "owner@test.example"}, headers=self.owner)
        self.assertEqual(unknown.status_code, 404)
        self.assertEqual(duplicate.status_code, 409)


class UR12ListProjectMembers(ApiTestCase):  # Vaishnavi
    def test_member_can_list_members(self):
        self.member()
        response = self.client.get(
            "/projects/{}/members".format(self.project_id), headers=self.owner)
        self.assertEqual(response.status_code, 200)
        emails = [m["email"] for m in response.get_json()["members"]]
        self.assertEqual(emails, ["owner@test.example", "member@test.example"])

    def test_non_member_cannot_list_members(self):
        _, outsider = self.outsider()
        response = self.client.get(
            "/projects/{}/members".format(self.project_id), headers=outsider)
        self.assertEqual(response.status_code, 403)


class UR14SubmitBugReport(ApiTestCase):  # Kalyan
    def test_member_can_submit_report(self):
        response = self.create_bug("Login fails")
        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.get_json()["status"], "new")

    def test_empty_title_or_description_is_rejected(self):
        for body in ({"title": "  ", "description": "x"},
                     {"title": "x", "description": "  "}):
            with self.subTest(body=body):
                response = self.client.post(
                    self.bugs_url(), json=body, headers=self.owner)
                self.assertEqual(response.status_code, 400)

    def test_non_member_cannot_submit(self):
        _, outsider = self.outsider()
        self.assertEqual(self.create_bug(headers=outsider).status_code, 403)


class UR18SetBugSeverity(ApiTestCase):  # Kalyan
    def test_supported_severities_are_accepted(self):
        for number, severity in enumerate(["low", "medium", "high", "critical"]):
            with self.subTest(severity=severity):
                response = self.create_bug("Bug " + str(number), severity=severity)
                self.assertEqual(response.status_code, 201)
                self.assertEqual(response.get_json()["severity"], severity)

    def test_default_severity_is_medium(self):
        self.assertEqual(self.create_bug().get_json()["severity"], "medium")

    def test_unsupported_severity_is_rejected(self):
        self.assertEqual(self.create_bug(severity="extreme").status_code, 400)


class UR20ViewProjectBugs(ApiTestCase):  # Kalyan
    def test_member_sees_only_this_projects_bugs(self):
        self.create_bug("Mine")
        other = self.create_project("Other Project", self.owner)["id"]
        self.create_bug("Elsewhere", project_id=other)
        response = self.client.get(self.bugs_url(), headers=self.owner)
        self.assertEqual(response.status_code, 200)
        self.assertEqual([b["title"] for b in response.get_json()["bugs"]],
                         ["Mine"])

    def test_non_member_cannot_list_bugs(self):
        _, outsider = self.outsider()
        response = self.client.get(self.bugs_url(), headers=outsider)
        self.assertEqual(response.status_code, 403)


class UR21ViewBugReport(ApiTestCase):  # Kalyan
    def test_member_can_view_existing_bug(self):
        bug_id = self.create_bug("Detailed").get_json()["id"]
        response = self.client.get(
            "{}/{}".format(self.bugs_url(), bug_id), headers=self.owner)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json()["title"], "Detailed")

    def test_missing_bug_returns_not_found(self):
        response = self.client.get(
            "{}/999".format(self.bugs_url()), headers=self.owner)
        self.assertEqual(response.status_code, 404)


class UR22EditBugReport(ApiTestCase):  # Kalyan
    def test_supported_fields_are_updated(self):
        bug_id = self.create_bug().get_json()["id"]
        url = "{}/{}".format(self.bugs_url(), bug_id)
        response = self.client.patch(
            url, json={"title": "New title", "severity": "high"},
            headers=self.owner)
        self.assertEqual(response.status_code, 200)
        bug = self.client.get(url, headers=self.owner).get_json()
        self.assertEqual((bug["title"], bug["severity"]), ("New title", "high"))

    def test_invalid_fields_and_values_are_rejected(self):
        bug_id = self.create_bug().get_json()["id"]
        url = "{}/{}".format(self.bugs_url(), bug_id)
        for body in ({"status": "closed"}, {"title": ""},
                     {"priority": "immediate"}, {"environment": 3}):
            with self.subTest(body=body):
                response = self.client.patch(url, json=body, headers=self.owner)
                self.assertEqual(response.status_code, 400)


# ======================= Sprint 2 =========================================

class UR06ProtectPasswords(ApiTestCase):  # Chethan
    def test_password_is_stored_as_salted_hash(self):
        self.register("Second", "second@test.example", "SamePass123")
        rows = self.query("SELECT password_hash FROM users ORDER BY id")
        hashes = [row[0] for row in rows]
        for stored in hashes:
            self.assertNotIn("TestPass123", stored)
            self.assertNotIn("SamePass123", stored)
            self.assertEqual(stored.count("$"), 1)
        self.assertEqual(len(set(hashes)), len(hashes))

    def test_same_password_gives_different_hashes(self):
        self.assertNotEqual(main.hash_password("TestPass123"),
                            main.hash_password("TestPass123"))

    def test_correct_password_verifies_and_incorrect_does_not(self):
        stored = main.hash_password("TestPass123")
        self.assertTrue(main.verify_password("TestPass123", stored))
        self.assertFalse(main.verify_password("WrongPass123", stored))


class UR09ListMyProjects(ApiTestCase):  # Chethan
    def test_lists_only_my_projects(self):
        _, outsider = self.outsider()
        self.create_project("Outsider Project", outsider)
        response = self.client.get("/projects", headers=self.owner)
        self.assertEqual([p["name"] for p in response.get_json()["projects"]],
                         ["Team Project"])

    def test_empty_list_when_in_no_projects(self):
        _, outsider = self.outsider()
        response = self.client.get("/projects", headers=outsider)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json()["projects"], [])


class UR10UpdateProject(ApiTestCase):  # Chethan
    def test_creator_can_update_name(self):
        url = "/projects/{}".format(self.project_id)
        response = self.client.patch(url, json={"name": "Renamed"},
                                     headers=self.owner)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            self.client.get(url, headers=self.owner).get_json()["name"],
            "Renamed")

    def test_non_creator_cannot_update(self):
        _, member = self.member()
        response = self.client.patch(
            "/projects/{}".format(self.project_id),
            json={"description": "Changed"}, headers=member)
        self.assertEqual(response.status_code, 403)

    def test_invalid_input_and_duplicate_name_are_rejected(self):
        self.create_project("Taken", self.owner)
        url = "/projects/{}".format(self.project_id)
        self.assertEqual(
            self.client.patch(url, json={"name": " "},
                              headers=self.owner).status_code, 400)
        self.assertEqual(
            self.client.patch(url, json={"name": "Taken"},
                              headers=self.owner).status_code, 409)


class UR15ReproductionSteps(ApiTestCase):  # Shashank
    def test_steps_are_stored(self):
        bug_id = self.create_bug(
            reproduction_steps="1. Open login\n2. Click Login"
        ).get_json()["id"]
        bug = self.client.get("{}/{}".format(self.bugs_url(), bug_id),
                              headers=self.owner).get_json()
        self.assertEqual(bug["reproduction_steps"],
                         "1. Open login\n2. Click Login")


class UR16ExpectedAndActualResults(ApiTestCase):  # Shashank
    def test_both_values_are_stored(self):
        bug_id = self.create_bug(
            expected_result="Dashboard opens",
            actual_result="Nothing happens",
        ).get_json()["id"]
        bug = self.client.get("{}/{}".format(self.bugs_url(), bug_id),
                              headers=self.owner).get_json()
        self.assertEqual((bug["expected_result"], bug["actual_result"]),
                         ("Dashboard opens", "Nothing happens"))


class UR17Environment(ApiTestCase):  # Vaishnavi
    def test_environment_is_stored_on_submission(self):
        bug_id = self.create_bug(
            environment="Chrome 120, Windows 11").get_json()["id"]
        bug = self.client.get("{}/{}".format(self.bugs_url(), bug_id),
                              headers=self.owner).get_json()
        self.assertEqual(bug["environment"], "Chrome 120, Windows 11")


class UR19SetBugPriority(ApiTestCase):  # Shashank
    def test_supported_priorities_are_accepted(self):
        for number, priority in enumerate(["low", "normal", "high", "urgent"]):
            with self.subTest(priority=priority):
                response = self.create_bug("Bug " + str(number), priority=priority)
                self.assertEqual(response.status_code, 201)
                self.assertEqual(response.get_json()["priority"], priority)

    def test_default_priority_is_normal(self):
        self.assertEqual(self.create_bug().get_json()["priority"], "normal")

    def test_unsupported_priority_is_rejected(self):
        self.assertEqual(self.create_bug(priority="critical").status_code, 400)


class UR23PreventDuplicates(ApiTestCase):  # Kalyan
    def test_open_duplicate_is_rejected_ignoring_case(self):
        first_id = self.create_bug("Crash on save").get_json()["id"]
        response = self.create_bug("CRASH ON SAVE")
        self.assertEqual(response.status_code, 409)
        self.assertEqual(response.get_json()["duplicate_bug_id"], first_id)

    def test_resolved_or_closed_title_can_be_reused(self):
        for status in ("resolved", "closed"):
            with self.subTest(status=status):
                bug_id = self.create_bug("Reuse " + status).get_json()["id"]
                self.set_status(bug_id, status)
                self.assertEqual(
                    self.create_bug("Reuse " + status).status_code, 201)

    def test_same_title_allowed_in_another_project(self):
        self.create_bug("Shared title")
        other = self.create_project("Other Project", self.owner)["id"]
        self.assertEqual(
            self.create_bug("Shared title", project_id=other).status_code, 201)


class UR24ChangeStatus(ApiTestCase):  # Kalyan
    def test_supported_statuses_update_the_bug(self):
        bug_id = self.create_bug().get_json()["id"]
        for status in ("in_progress", "resolved", "closed", "new"):
            with self.subTest(status=status):
                self.assertEqual(self.set_status(bug_id, status).status_code, 200)
                bug = self.client.get("{}/{}".format(self.bugs_url(), bug_id),
                                      headers=self.owner).get_json()
                self.assertEqual(bug["status"], status)

    def test_unsupported_status_is_rejected(self):
        bug_id = self.create_bug().get_json()["id"]
        self.assertEqual(self.set_status(bug_id, "waiting").status_code, 400)


class UR25StatusHistory(ApiTestCase):  # Kalyan
    def test_genuine_change_records_old_and_new_status(self):
        bug_id = self.create_bug().get_json()["id"]
        self.set_status(bug_id, "in_progress")
        rows = self.query(
            "SELECT old_status, new_status, changed_by FROM bug_status_history "
            "WHERE bug_id = ?", (bug_id,))
        self.assertEqual(rows, [("new", "in_progress", self.owner_id)])

    def test_same_status_adds_no_history_entry(self):
        bug_id = self.create_bug().get_json()["id"]
        self.set_status(bug_id, "in_progress")
        self.set_status(bug_id, "in_progress")
        rows = self.query(
            "SELECT COUNT(*) FROM bug_status_history WHERE bug_id = ?",
            (bug_id,))
        self.assertEqual(rows, [(1,)])


class UR26AssignBug(ApiTestCase):  # Kalyan
    def assign(self, bug_id, assignee_id):
        return self.client.patch(
            "{}/{}/assignee".format(self.bugs_url(), bug_id),
            json={"assignee_id": assignee_id}, headers=self.owner)

    def test_bug_can_be_assigned_to_member(self):
        member_id, _ = self.member()
        bug_id = self.create_bug().get_json()["id"]
        response = self.assign(bug_id, member_id)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json()["assignee_id"], member_id)

    def test_non_member_cannot_be_assigned(self):
        outsider_id, _ = self.outsider()
        bug_id = self.create_bug().get_json()["id"]
        self.assertEqual(self.assign(bug_id, outsider_id).status_code, 400)


class UR33FilterBySeverityAndPriority(ApiTestCase):  # Vaishnavi
    def setUp(self):
        super().setUp()
        self.create_bug("High urgent", severity="high", priority="urgent")
        self.create_bug("Low normal", severity="low", priority="normal")

    def search(self, query):
        return self.client.get(
            "{}/search?{}".format(self.bugs_url(), query), headers=self.owner)

    def test_valid_filters_return_only_matching_bugs(self):
        for query in ("severity=high", "priority=urgent",
                      "severity=high&priority=urgent"):
            with self.subTest(query=query):
                titles = [b["title"] for b in self.search(query).get_json()["bugs"]]
                self.assertEqual(titles, ["High urgent"])

    def test_unsupported_filter_values_are_rejected(self):
        for query in ("severity=extreme", "priority=immediate"):
            with self.subTest(query=query):
                self.assertEqual(self.search(query).status_code, 400)


class UR35ExportCsv(ApiTestCase):  # Vaishnavi
    def test_csv_has_content_type_headings_and_rows(self):
        self.create_bug("Export me")
        response = self.client.get(
            "{}/export".format(self.bugs_url()), headers=self.owner)
        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.content_type.startswith("text/csv"))
        lines = response.data.decode("utf-8").splitlines()
        self.assertTrue(lines[0].startswith("id,title,description"))
        self.assertEqual(len(lines), 2)
        self.assertIn("Export me", lines[1])

    def test_non_member_cannot_export(self):
        _, outsider = self.outsider()
        response = self.client.get(
            "{}/export".format(self.bugs_url()), headers=outsider)
        self.assertEqual(response.status_code, 403)


if __name__ == "__main__":
    unittest.main()
