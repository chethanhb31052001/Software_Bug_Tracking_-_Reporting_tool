import sqlite3
import tempfile
import unittest
from pathlib import Path
import main
import hashlib

class BugTrackingApiTests(unittest.TestCase):
    def setUp(self):
        self.temp_directory = tempfile.TemporaryDirectory()
        main.DATABASE_PATH = Path(self.temp_directory.name) / "test_bug_tracker.db"
        main.initialize_database()
        self.client = main.app.test_client()
        self.client.post(
            "/users",
            json={
                "name": "Test Reporter",
                "email": "reporter@test.example",
                "password": "TestPass123"
            }
        )
        login_response = self.client.post(
            "/auth/login",
            json={
                "email": "reporter@test.example",
                "password": "TestPass123"
            }
        )
        token = login_response.get_json()["access_token"]
        self.auth_headers = {"Authorization": "Bearer " + token}
        project_response = self.client.post(
            "/projects",
            json={"name": "Test Project"},
            headers=self.auth_headers
        )
        self.project_id = project_response.get_json()["id"]
    def tearDown(self):
        self.temp_directory.cleanup()
    def test_health_endpoint_returns_running_message(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.get_json(),
            {"message": "Bug Tracking API is running"}
        )
    def test_user_can_log_in_with_correct_password(self):
        response = self.client.post(
            "/auth/login",
            json={
                "email": "reporter@test.example",
                "password": "TestPass123"
            }
        )
        self.assertEqual(response.status_code, 200)
        self.assertIn("access_token", response.get_json())
    def test_login_rejects_wrong_password(self):
        response = self.client.post(
            "/auth/login",
            json={
                "email": "reporter@test.example",
                "password": "WrongPass123"
            }
        )
        self.assertEqual(response.status_code, 401)
    def test_password_is_stored_as_hash_not_plain_text(self):
        connection = sqlite3.connect(main.DATABASE_PATH)
        try:
            row = connection.execute(
                "SELECT password_hash FROM users WHERE email = ?",
                ("reporter@test.example",)
            ).fetchone()
        finally:
            connection.close()

        self.assertIsNotNone(row)
        stored_password = row[0]
        self.assertNotEqual(stored_password, "TestPass123")
        self.assertIn("$", stored_password)

        self.assertTrue(
            main.verify_password("TestPass123", stored_password)
        )
        self.assertFalse(
            main.verify_password("WrongPass123", stored_password)
        )
    def test_duplicate_email_is_rejected(self):
        response = self.client.post(
            "/users",
            json={
                "name": "Another Reporter",
                "email": "reporter@test.example",
                "password": "AnotherPass123"
            }
        )
        self.assertEqual(response.status_code, 409)
    def test_project_creation_requires_login(self):
        response = self.client.post(
            "/projects",
            json={"name": "Unauthorised Project"}
        )
        self.assertEqual(response.status_code, 401)
    def test_project_member_can_submit_bug(self):
        response = self.client.post(
            "/projects/{}/bugs".format(self.project_id),
            json={
                "title": "Login button fails",
                "description": "Clicking the login button does nothing."
            },
            headers=self.auth_headers
        )
        self.assertEqual(response.status_code, 201)
    def test_duplicate_open_bug_title_is_rejected(self):
        bug_data = {
            "title": "Duplicate test bug",
            "description": "Testing duplicate prevention."
        }
        first_response = self.client.post(
            "/projects/{}/bugs".format(self.project_id),
            json=bug_data,
            headers=self.auth_headers
        )
        self.assertEqual(first_response.status_code, 201)
        second_response = self.client.post(
            "/projects/{}/bugs".format(self.project_id),
            json=bug_data,
            headers=self.auth_headers
        )
        self.assertEqual(second_response.status_code, 409)
    def test_project_member_can_list_bugs(self):
        self.client.post(
            "/projects/{}/bugs".format(self.project_id),
            json={
                "title": "List test bug",
                "description": "Testing the bug list."
            },
            headers=self.auth_headers
        )
        response = self.client.get(
            "/projects/{}/bugs".format(self.project_id),
            headers=self.auth_headers
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.get_json()["bugs"]), 1)
        self.assertEqual(
            response.get_json()["bugs"][0]["title"],
            "List test bug"
        )
    def test_project_member_can_add_and_list_comments(self):
        bug_response = self.client.post(
            "/projects/{}/bugs".format(self.project_id),
            json={
                "title": "Comment test bug",
                "description": "Testing bug comments."
            },
            headers=self.auth_headers
        )
        bug_id = bug_response.get_json()["id"]
        comments_url = "/projects/{}/bugs/{}/comments".format(
            self.project_id, bug_id
        )
        add_response = self.client.post(
            comments_url,
            json={"comment_text": "I can reproduce this."},
            headers=self.auth_headers
        )
        self.assertEqual(add_response.status_code, 201)
        list_response = self.client.get(
            comments_url,
            headers=self.auth_headers
        )
        self.assertEqual(list_response.status_code, 200)
        self.assertEqual(
            list_response.get_json()["comments"][0]["comment_text"],
            "I can reproduce this."
        )
    def test_status_change_is_recorded_in_history(self):
        bug_response = self.client.post(
            "/projects/{}/bugs".format(self.project_id),
            json={
                "title": "History test bug",
                "description": "Testing status history."
            },
            headers=self.auth_headers
        )
        bug_id = bug_response.get_json()["id"]
        change_response = self.client.patch(
            "/projects/{}/bugs/{}/status".format(self.project_id, bug_id),
            json={"status": "in_progress"},
            headers=self.auth_headers
        )
        self.assertEqual(change_response.status_code, 200)
        connection = sqlite3.connect(main.DATABASE_PATH)
        history = connection.execute(
            """
            SELECT old_status, new_status
            FROM bug_status_history
            WHERE bug_id = ?
            """,
            (bug_id,)
        ).fetchone()
        connection.close()
        self.assertEqual(history, ("new", "in_progress"))
    def test_member_can_view_project_and_project_list(self):
        # The first user can view their own project.
        project_response = self.client.get(
            "/projects/{}".format(self.project_id),
            headers=self.auth_headers
        )
        self.assertEqual(project_response.status_code, 200)
        self.assertEqual(project_response.get_json()["id"], self.project_id)

        # Register a second user.
        registration_response = self.client.post(
            "/users",
            json={
                "name": "Second Reporter",
                "email": "second@test.example",
                "password": "SecondPass123"
            }
        )
        self.assertEqual(registration_response.status_code, 201)

        # Log in as the second user.
        login_response = self.client.post(
            "/auth/login",
            json={
                "email": "second@test.example",
                "password": "SecondPass123"
            }
        )
        self.assertEqual(login_response.status_code, 200)

        second_token = login_response.get_json()["access_token"]
        second_headers = {
            "Authorization": "Bearer " + second_token
        }

        # Create a project belonging to the second user.
        second_project_response = self.client.post(
            "/projects",
            json={"name": "Second User Project"},
            headers=second_headers
        )
        self.assertEqual(second_project_response.status_code, 201)
        second_project_id = second_project_response.get_json()["id"]

        # The first user should see only their own project.
        first_list_response = self.client.get(
            "/projects",
            headers=self.auth_headers
        )
        self.assertEqual(first_list_response.status_code, 200)

        first_project_ids = [
            project["id"]
            for project in first_list_response.get_json()["projects"]
        ]
        self.assertIn(self.project_id, first_project_ids)
        self.assertNotIn(second_project_id, first_project_ids)

        # The second user should see only their own project.
        second_list_response = self.client.get(
            "/projects",
            headers=second_headers
        )
        self.assertEqual(second_list_response.status_code, 200)

        second_project_ids = [
            project["id"]
            for project in second_list_response.get_json()["projects"]
        ]
        self.assertIn(second_project_id, second_project_ids)
        self.assertNotIn(self.project_id, second_project_ids)

    def test_member_can_search_bugs_by_status(self):
        bug_response = self.client.post(
            "/projects/{}/bugs".format(self.project_id),
            json={
                "title": "Search test bug",
                "description": "Testing search filters."
            },
            headers=self.auth_headers
        )
        bug_id = bug_response.get_json()["id"]
        self.client.patch(
            "/projects/{}/bugs/{}/status".format(
                self.project_id, bug_id
            ),
            json={"status": "in_progress"},
            headers=self.auth_headers
        )
        search_response = self.client.get(
            "/projects/{}/bugs/search?status=in_progress".format(
                self.project_id
            ),
            headers=self.auth_headers
        )
        self.assertEqual(search_response.status_code, 200)
        self.assertEqual(
            search_response.get_json()["bugs"][0]["title"],
            "Search test bug"
        )
    def test_member_can_export_bugs_as_csv(self):
        self.client.post(
            "/projects/{}/bugs".format(self.project_id),
            json={
                "title": "CSV export test bug",
                "description": "Testing CSV export."
            },
            headers=self.auth_headers
        )
        response = self.client.get(
            "/projects/{}/bugs/export".format(self.project_id),
            headers=self.auth_headers
        )
        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.content_type.startswith("text/csv"))
        self.assertIn(b"CSV export test bug", response.data)
    def test_creator_can_add_and_list_project_member(self):
        self.client.post(
            "/users",
            json={
                "name": "Second Reporter",
                "email": "second@test.example",
                "password": "SecondPass123"
            }
        )
        add_response = self.client.post(
            "/projects/{}/members".format(self.project_id),
            json={"email": "second@test.example"},
            headers=self.auth_headers
        )
        self.assertEqual(add_response.status_code, 201)
        list_response = self.client.get(
            "/projects/{}/members".format(self.project_id),
            headers=self.auth_headers
        )
        self.assertEqual(list_response.status_code, 200)
        self.assertEqual(len(list_response.get_json()["members"]), 2)
    def test_creator_can_update_project_name_and_description(self):
        response = self.client.patch(
            "/projects/{}".format(self.project_id),
            json={
                "name": "Updated Test Project",
                "description": "Updated test description."
            },
            headers=self.auth_headers
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.get_json()["updated_fields"]["name"],
            "Updated Test Project"
        )
        self.assertEqual(
            response.get_json()["updated_fields"]["description"],
            "Updated test description."
        )

        project_response = self.client.get(
            "/projects/{}".format(self.project_id),
            headers=self.auth_headers
        )

        self.assertEqual(project_response.status_code, 200)
        self.assertEqual(
            project_response.get_json()["name"],
            "Updated Test Project"
        )
        self.assertEqual(
            project_response.get_json()["description"],
            "Updated test description."
        )

    def test_user_can_view_and_update_own_profile(self):
        profile_response = self.client.get(
            "/users/me",
            headers=self.auth_headers
        )
        self.assertEqual(profile_response.status_code, 200)
        update_response = self.client.patch(
            "/users/me",
            json={"name": "Updated Test Reporter"},
            headers=self.auth_headers
        )
        self.assertEqual(update_response.status_code, 200)
        updated_profile = self.client.get(
            "/users/me",
            headers=self.auth_headers
        )
        self.assertEqual(
            updated_profile.get_json()["name"],
            "Updated Test Reporter"
        )
    def test_member_can_assign_and_view_assigned_bug(self):
        bug_response = self.client.post(
            "/projects/{}/bugs".format(self.project_id),
            json={
                "title": "Assignment test bug",
                "description": "Testing assignment."
            },
            headers=self.auth_headers
        )
        bug_id = bug_response.get_json()["id"]
        assign_response = self.client.patch(
            "/projects/{}/bugs/{}/assignee".format(
                self.project_id, bug_id
            ),
            json={"assignee_id": 1},
            headers=self.auth_headers
        )
        self.assertEqual(assign_response.status_code, 200)
        assigned_response = self.client.get(
            "/projects/{}/bugs/assigned-to-me".format(self.project_id),
            headers=self.auth_headers
        )
        self.assertEqual(assigned_response.status_code, 200)
        self.assertEqual(assigned_response.get_json()["bugs"][0]["id"], bug_id)
    def test_member_can_view_and_edit_bug_details(self):
        create_response = self.client.post(
            "/projects/{}/bugs".format(self.project_id),
            json={
                "title": "Edit test bug",
                "description": "Testing bug details."
            },
            headers=self.auth_headers
        )
        bug_id = create_response.get_json()["id"]
        bug_url = "/projects/{}/bugs/{}".format(self.project_id, bug_id)
        details_response = self.client.get(
            bug_url,
            headers=self.auth_headers
        )
        self.assertEqual(details_response.status_code, 200)
        edit_response = self.client.patch(
            bug_url,
            json={"environment": "Test environment"},
            headers=self.auth_headers
        )
        self.assertEqual(edit_response.status_code, 200)
        updated_response = self.client.get(
            bug_url,
            headers=self.auth_headers
        )
        self.assertEqual(
            updated_response.get_json()["environment"],
            "Test environment"
        )
    def test_member_can_view_project_bug_summary(self):
        self.client.post(
            "/projects/{}/bugs".format(self.project_id),
            json={
                "title": "Summary test bug",
                "description": "Testing the project summary."
            },
            headers=self.auth_headers
        )
        response = self.client.get(
            "/projects/{}/reports/summary".format(self.project_id),
            headers=self.auth_headers
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json()["total_bugs"], 1)
        self.assertEqual(response.get_json()["by_status"]["new"], 1)
    def test_user_can_log_out(self):
        logout_response = self.client.post(
            "/auth/logout",
            headers=self.auth_headers
        )
        self.assertEqual(logout_response.status_code, 200)
        profile_response = self.client.get(
            "/users/me",
            headers=self.auth_headers
        )
        self.assertEqual(profile_response.status_code, 401)
    def test_project_creator_can_remove_member(self):
        self.client.post(
            "/users",
            json={
                "name": "Member To Remove",
                "email": "remove@test.example",
                "password": "RemovePass123"
            }
        )
        add_response = self.client.post(
            "/projects/{}/members".format(self.project_id),
            json={"email": "remove@test.example"},
            headers=self.auth_headers
        )
        self.assertEqual(add_response.status_code, 201)
        member_id = add_response.get_json()["user_id"]
        remove_response = self.client.delete(
            "/projects/{}/members/{}".format(self.project_id, member_id),
            headers=self.auth_headers
        )
        self.assertEqual(remove_response.status_code, 200)
    def test_project_creator_cannot_remove_themselves(self):
        response = self.client.delete(
            "/projects/{}/members/1".format(self.project_id),
            headers=self.auth_headers
        )
        self.assertEqual(response.status_code, 400)
    def test_user_registration_rejects_invalid_input(self):
        response = self.client.post(
            "/users",
            json={
                "name": "Invalid User",
                "email": "not-an-email",
                "password": "short"
            }
        )
        self.assertEqual(response.status_code, 400)
    def test_bug_creation_rejects_invalid_severity(self):
        response = self.client.post(
            "/projects/{}/bugs".format(self.project_id),
            json={
                "title": "Invalid severity test",
                "description": "Testing severity validation.",
                "severity": "extreme"
            },
            headers=self.auth_headers
        )
        self.assertEqual(response.status_code, 400)
    def test_bug_search_rejects_invalid_status(self):
        response = self.client.get(
            "/projects/{}/bugs/search?status=unknown".format(self.project_id),
            headers=self.auth_headers
        )
        self.assertEqual(response.status_code, 400)
    def test_non_member_cannot_submit_bug(self):
        self.client.post(
            "/users",
            json={
                "name": "Non Member",
                "email": "nonmember@test.example",
                "password": "NonMember123"
            }
        )
        login = self.client.post(
            "/auth/login",
            json={
                "email": "nonmember@test.example",
                "password": "NonMember123"
            }
        )
        token = login.get_json()["access_token"]
        response = self.client.post(
            "/projects/{}/bugs".format(self.project_id),
            json={"title": "Blocked bug", "description": "Not a member."},
            headers={"Authorization": "Bearer " + token}
        )
        self.assertEqual(response.status_code, 403)
    def test_bug_assignment_rejects_non_member(self):
        user_response = self.client.post(
            "/users",
            json={
                "name": "Non Member",
                "email": "nonmember@test.example",
                "password": "NonMember123"
            }
        )
        non_member_id = user_response.get_json()["id"]
        bug_response = self.client.post(
            "/projects/{}/bugs".format(self.project_id),
            json={"title": "Assign test bug", "description": "Testing assignment."},
            headers=self.auth_headers
        )
        bug_id = bug_response.get_json()["id"]
        response = self.client.patch(
            "/projects/{}/bugs/{}/assignee".format(self.project_id, bug_id),
            json={"assignee_id": non_member_id},
            headers=self.auth_headers
        )
        self.assertEqual(response.status_code, 400)
    def test_bug_edit_rejects_empty_title(self):
        bug_response = self.client.post(
            "/projects/{}/bugs".format(self.project_id),
            json={"title": "Edit test bug", "description": "Testing editing."},
            headers=self.auth_headers
        )
        bug_id = bug_response.get_json()["id"]
        response = self.client.patch(
            "/projects/{}/bugs/{}".format(self.project_id, bug_id),
            json={"title": "   "},
            headers=self.auth_headers
        )
        self.assertEqual(response.status_code, 400)
    def test_comment_rejects_blank_text(self):
        bug_response = self.client.post(
            "/projects/{}/bugs".format(self.project_id),
            json={"title": "Comment test bug", "description": "Testing comments."},
            headers=self.auth_headers
        )
        bug_id = bug_response.get_json()["id"]
        response = self.client.post(
            "/projects/{}/bugs/{}/comments".format(self.project_id, bug_id),
            json={"comment_text": "   "},
            headers=self.auth_headers
        )
        self.assertEqual(response.status_code, 400)
    def test_empty_project_csv_contains_headers(self):
        response = self.client.get(
            "/projects/{}/bugs/export".format(self.project_id),
            headers=self.auth_headers
        )
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"id,title,description", response.data)
    def test_bug_search_rejects_invalid_severity(self):
        response = self.client.get(
            "/projects/{}/bugs/search?severity=extreme".format(self.project_id),
            headers=self.auth_headers
        )
        self.assertEqual(response.status_code, 400)
    def test_protected_routes_reject_requests_without_login(self):
        requests = [
            ("GET", "/projects/{}/bugs".format(self.project_id), None),
            ("PATCH", "/projects/{}/bugs/1/status".format(self.project_id),
             {"status": "resolved"}),
            ("PATCH", "/projects/{}/bugs/1/assignee".format(self.project_id),
             {"assignee_id": None}),
            ("POST", "/projects/{}/bugs/1/comments".format(self.project_id),
             {"comment_text": "A test comment"}),
            ("GET", "/projects/{}/bugs/1/comments".format(self.project_id), None),
            ("GET", "/projects/{}/bugs/1".format(self.project_id), None),
            ("PATCH", "/projects/{}/bugs/1".format(self.project_id),
             {"environment": "Test"}),
            ("POST", "/projects/{}/members".format(self.project_id),
             {"email": "new@test.example"}),
            ("GET", "/projects/{}/members".format(self.project_id), None),
            ("GET", "/projects/{}/bugs/search".format(self.project_id), None),
            ("GET", "/projects/{}/reports/summary".format(self.project_id), None),
            ("GET", "/projects/{}/bugs/assigned-to-me".format(self.project_id), None),
            ("GET", "/projects", None),
            ("GET", "/users/me", None),
            ("PATCH", "/users/me", {"name": "New Name"}),
            ("DELETE", "/projects/{}/members/2".format(self.project_id), None),
            ("PATCH", "/projects/{}".format(self.project_id),
             {"description": "Updated"}),
            ("GET", "/projects/{}".format(self.project_id), None),
            ("GET", "/projects/{}/bugs/export".format(self.project_id), None),
        ]
        for method, path, payload in requests:
            response = self.client.open(
                path,
                method=method,
                json=payload
            )
            self.assertEqual(response.status_code, 401, path)
    def test_status_update_rejects_unknown_status(self):
        response = self.client.patch(
            "/projects/{}/bugs/1/status".format(self.project_id),
            json={"status": "unknown"},
            headers=self.auth_headers
        )
        self.assertEqual(response.status_code, 400)
    def test_status_update_returns_404_for_missing_bug(self):
        response = self.client.patch(
            "/projects/{}/bugs/999/status".format(self.project_id),
            json={"status": "resolved"},
            headers=self.auth_headers
        )
        self.assertEqual(response.status_code, 404)
    def test_bug_assignment_can_be_cleared(self):
        bug_response = self.client.post(
            "/projects/{}/bugs".format(self.project_id),
            json={"title": "Clear assignment", "description": "Test"},
            headers=self.auth_headers
        )
        bug_id = bug_response.get_json()["id"]
        response = self.client.patch(
            "/projects/{}/bugs/{}/assignee".format(self.project_id, bug_id),
            json={"assignee_id": None},
            headers=self.auth_headers
        )
        self.assertEqual(response.status_code, 200)
        self.assertIsNone(response.get_json()["assignee_id"])
    def test_bug_edit_rejects_unknown_fields(self):
        bug_response = self.client.post(
            "/projects/{}/bugs".format(self.project_id),
            json={"title": "Edit fields", "description": "Test"},
            headers=self.auth_headers
        )
        bug_id = bug_response.get_json()["id"]
        response = self.client.patch(
            "/projects/{}/bugs/{}".format(self.project_id, bug_id),
            json={"unknown_field": "value"},
            headers=self.auth_headers
        )
        self.assertEqual(response.status_code, 400)
    def test_project_update_rejects_duplicate_name(self):
        second_project = self.client.post(
            "/projects",
            json={"name": "Another Project"},
            headers=self.auth_headers
        )
        second_project_id = second_project.get_json()["id"]
        response = self.client.patch(
            "/projects/{}".format(second_project_id),
            json={"name": "Test Project"},
            headers=self.auth_headers
        )
        self.assertEqual(response.status_code, 409)
    def test_registration_and_login_reject_invalid_inputs(self):
        invalid_json_user = self.client.post(
            "/users",
            data="{",
            content_type="application/json"
        )
        self.assertEqual(invalid_json_user.status_code, 400)
        wrong_type_user = self.client.post(
            "/users",
            json={
                "name": 123,
                "email": "person@test.example",
                "password": "TestPass123"
            }
        )
        self.assertEqual(wrong_type_user.status_code, 400)
        invalid_json_login = self.client.post(
            "/auth/login",
            data="{",
            content_type="application/json"
        )
        self.assertEqual(invalid_json_login.status_code, 400)
        wrong_type_login = self.client.post(
            "/auth/login",
            json={"email": 123, "password": "TestPass123"}
        )
        self.assertEqual(wrong_type_login.status_code, 400)
    def test_project_creation_rejects_invalid_inputs(self):
        invalid_json = self.client.post(
            "/projects",
            data="{",
            content_type="application/json",
            headers=self.auth_headers
        )
        self.assertEqual(invalid_json.status_code, 400)
        wrong_type = self.client.post(
            "/projects",
            json={"name": 123, "description": ""},
            headers=self.auth_headers
        )
        self.assertEqual(wrong_type.status_code, 400)
        empty_name = self.client.post(
            "/projects",
            json={"name": "   "},
            headers=self.auth_headers
        )
        self.assertEqual(empty_name.status_code, 400)
    def _protected_requests(self):
            project_id = self.project_id
            return [
                ("POST", "/projects", {"name": "Auth probe"}),
                ("POST", "/projects/{}/bugs".format(project_id),
                 {"title": "Auth probe bug", "description": "Testing authentication."}),
                ("GET", "/projects/{}/bugs".format(project_id), None),
                ("PATCH", "/projects/{}/bugs/1/status".format(project_id),
                 {"status": "resolved"}),
                ("PATCH", "/projects/{}/bugs/1/assignee".format(project_id),
                 {"assignee_id": None}),
                ("POST", "/projects/{}/bugs/1/comments".format(project_id),
                 {"comment_text": "Authentication test."}),
                ("GET", "/projects/{}/bugs/1/comments".format(project_id), None),
                ("GET", "/projects/{}/bugs/1".format(project_id), None),
                ("PATCH", "/projects/{}/bugs/1".format(project_id),
                 {"environment": "Test"}),
                ("POST", "/projects/{}/members".format(project_id),
                 {"email": "new@test.example"}),
                ("GET", "/projects/{}/members".format(project_id), None),
                ("GET", "/projects/{}/bugs/search".format(project_id), None),
                ("GET", "/projects/{}/reports/summary".format(project_id), None),
                ("GET", "/projects/{}/bugs/assigned-to-me".format(project_id), None),
                ("GET", "/projects", None),
                ("GET", "/users/me", None),
                ("PATCH", "/users/me", {"name": "Updated Name"}),
                ("DELETE", "/projects/{}/members/2".format(project_id), None),
                ("PATCH", "/projects/{}".format(project_id),
                 {"description": "Updated description."}),
                ("GET", "/projects/{}".format(project_id), None),
                ("GET", "/projects/{}/bugs/export".format(project_id), None),
            ]
    def test_protected_routes_reject_invalid_bearer_token(self):
            headers = {"Authorization": "Bearer invalid-test-token"}
            for method, path, payload in self._protected_requests():
                response = self.client.open(
                    path,
                    method=method,
                    json=payload,
                    headers=headers
                )
                self.assertEqual(response.status_code, 401, path)
    def test_protected_routes_reject_expired_token(self):
            token = self.auth_headers["Authorization"][len("Bearer "):]
            token_hash = hashlib.sha256(token.encode("utf-8")).hexdigest()
            connection = sqlite3.connect(main.DATABASE_PATH)
            connection.execute(
                "UPDATE auth_tokens SET expires_at = ? WHERE token_hash = ?",
                ("2000-01-01T00:00:00+00:00", token_hash)
            )
            connection.commit()
            connection.close()
            for method, path, payload in self._protected_requests():
                response = self.client.open(
                    path,
                    method=method,
                    json=payload,
                    headers=self.auth_headers
                )
                self.assertEqual(response.status_code, 401, path)
    def test_password_and_logout_error_cases(self):
        self.assertFalse(
            main.verify_password("TestPass123", "bad-hash-format")
        )
        self.assertFalse(
            main.verify_password("TestPass123", None)
        )

        missing_token = self.client.post("/auth/logout")
        self.assertEqual(missing_token.status_code, 401)

        unknown_token = self.client.post(
            "/auth/logout",
            headers={"Authorization": "Bearer unknown-test-token"}
        )
        self.assertEqual(unknown_token.status_code, 401)

    def test_duplicate_project_name_is_rejected(self):
        response = self.client.post(
            "/projects",
            json={"name": "Test Project"},
            headers=self.auth_headers
        )
        self.assertEqual(response.status_code, 409)

    def test_bug_creation_validation_cases(self):
        bugs_url = "/projects/{}/bugs".format(self.project_id)

        invalid_json = self.client.post(
            bugs_url,
            data="{",
            content_type="application/json",
            headers=self.auth_headers
        )
        self.assertEqual(invalid_json.status_code, 400)

        invalid_cases = [
            {"title": 123, "description": "Description"},
            {"title": "   ", "description": "Description"},
            {
                "title": "Priority validation",
                "description": "Description",
                "priority": "immediate"
            }
        ]

        for bug_data in invalid_cases:
            response = self.client.post(
                bugs_url,
                json=bug_data,
                headers=self.auth_headers
            )
            self.assertEqual(response.status_code, 400)

        no_login = self.client.post(
            bugs_url,
            json={"title": "No login", "description": "Testing auth."}
        )
        self.assertEqual(no_login.status_code, 401)

    def test_bug_edit_validation_cases(self):
        create_response = self.client.post(
            "/projects/{}/bugs".format(self.project_id),
            json={
                "title": "Edit validation test",
                "description": "Initial description."
            },
            headers=self.auth_headers
        )
        bug_id = create_response.get_json()["id"]
        bug_url = "/projects/{}/bugs/{}".format(self.project_id, bug_id)

        invalid_json = self.client.patch(
            bug_url,
            data="{",
            content_type="application/json",
            headers=self.auth_headers
        )
        self.assertEqual(invalid_json.status_code, 400)

        invalid_cases = [
            {"environment": 123},
            {"description": "   "},
            {"severity": "extreme"},
            {"priority": "immediate"}
        ]

        for bug_data in invalid_cases:
            response = self.client.patch(
                bug_url,
                json=bug_data,
                headers=self.auth_headers
            )
            self.assertEqual(response.status_code, 400)

    def test_search_filters_and_profile_validation(self):
        self.client.post(
            "/projects/{}/bugs".format(self.project_id),
            json={
                "title": "Needle search case",
                "description": "Matching search description.",
                "severity": "high",
                "priority": "urgent"
            },
            headers=self.auth_headers
        )

        search_url = "/projects/{}/bugs/search".format(self.project_id)
        for query in ("q=Needle", "severity=high", "priority=urgent"):
            response = self.client.get(
                search_url + "?" + query,
                headers=self.auth_headers
            )
            self.assertEqual(response.status_code, 200)
            self.assertEqual(len(response.get_json()["bugs"]), 1)

        invalid_json = self.client.patch(
            "/users/me",
            data="{",
            content_type="application/json",
            headers=self.auth_headers
        )
        self.assertEqual(invalid_json.status_code, 400)

        empty_name = self.client.patch(
            "/users/me",
            json={"name": "   "},
            headers=self.auth_headers
        )
        self.assertEqual(empty_name.status_code, 400)

    def test_project_update_validation_cases(self):
        project_url = "/projects/{}".format(self.project_id)

        invalid_json = self.client.patch(
            project_url,
            data="{",
            content_type="application/json",
            headers=self.auth_headers
        )
        self.assertEqual(invalid_json.status_code, 400)

        invalid_cases = [
            {"name": "   "},
            {"description": 123},
            {}
        ]

        for project_data in invalid_cases:
            response = self.client.patch(
                project_url,
                json=project_data,
                headers=self.auth_headers
            )
            self.assertEqual(response.status_code, 400)

    def test_project_member_add_error_cases(self):
        members_url = "/projects/{}/members".format(self.project_id)

        invalid_json = self.client.post(
            members_url,
            data="{",
            content_type="application/json",
            headers=self.auth_headers
        )
        self.assertEqual(invalid_json.status_code, 400)

        missing_email = self.client.post(
            members_url,
            json={},
            headers=self.auth_headers
        )
        self.assertEqual(missing_email.status_code, 400)

        unknown_user = self.client.post(
            members_url,
            json={"email": "missing@test.example"},
            headers=self.auth_headers
        )
        self.assertEqual(unknown_user.status_code, 404)

        duplicate_member = self.client.post(
            members_url,
            json={"email": "reporter@test.example"},
            headers=self.auth_headers
        )
        self.assertEqual(duplicate_member.status_code, 409)

        missing_project = self.client.post(
            "/projects/999/members",
            json={"email": "missing@test.example"},
            headers=self.auth_headers
        )
        self.assertEqual(missing_project.status_code, 404)

        self.client.post(
            "/users",
            json={
                "name": "Another Reporter",
                "email": "another@test.example",
                "password": "AnotherPass123"
            }
        )
        other_login = self.client.post(
            "/auth/login",
            json={
                "email": "another@test.example",
                "password": "AnotherPass123"
            }
        )
        other_token = other_login.get_json()["access_token"]

        not_creator = self.client.post(
            members_url,
            json={"email": "reporter@test.example"},
            headers={"Authorization": "Bearer " + other_token}
        )
        self.assertEqual(not_creator.status_code, 403)
    def test_assigned_bugs_is_empty_when_none_are_assigned(self):
        response = self.client.get(
            "/projects/{}/bugs/assigned-to-me".format(self.project_id),
            headers=self.auth_headers
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json()["bugs"], [])
if __name__ == "__main__":
    unittest.main()




