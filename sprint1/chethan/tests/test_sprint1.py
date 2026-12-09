
"""Sprint 1 tests for Chethan's assigned user stories."""

import hashlib
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path

from sprint1.chethan.implementation.registration import Registration
from sprint1.chethan.implementation.profile_management import ProfileManagement


class RegistrationTests(unittest.TestCase):

    def setUp(self):
        self.temp_directory = tempfile.TemporaryDirectory()
        database_path = Path(self.temp_directory.name) / "test_users.db"
        self.registration = Registration(database_path)

    def tearDown(self):
        self.temp_directory.cleanup()

    def test_valid_registration_creates_account(self):
        result = self.registration.register(
            "Test Reporter",
            "reporter@test.example",
            "TestPass123"
        )

        self.assertEqual(result["status"], 201)
        self.assertEqual(result["name"], "Test Reporter")
        self.assertEqual(result["email"], "reporter@test.example")

    def test_registration_rejects_invalid_details(self):
        result = self.registration.register(
            "",
            "reporter@test.example",
            "TestPass123"
        )

        self.assertEqual(result["status"], 400)

    def test_registration_rejects_non_text_fields(self):
        result = self.registration.register(
            123,
            "reporter@test.example",
            "TestPass123"
        )

        self.assertEqual(result["status"], 400)

    def test_duplicate_email_is_rejected(self):
        self.registration.register(
            "First Reporter",
            "reporter@test.example",
            "TestPass123"
        )

        result = self.registration.register(
            "Second Reporter",
            "reporter@test.example",
            "AnotherPass123"
        )

        self.assertEqual(result["status"], 409)

    def test_email_is_normalised(self):
        result = self.registration.register(
            "Test Reporter",
            "  REPORTER@TEST.EXAMPLE  ",
            "TestPass123"
        )

        self.assertEqual(result["status"], 201)
        self.assertEqual(result["email"], "reporter@test.example")

    def test_password_is_stored_as_hash(self):
        self.registration.register(
            "Test Reporter",
            "reporter@test.example",
            "TestPass123"
        )

        user = self.registration.get_user("reporter@test.example")

        self.assertIsNotNone(user)
        self.assertNotEqual(user["password_hash"], "TestPass123")
        self.assertIn("$", user["password_hash"])

        self.assertTrue(
            self.registration.verify_password(
                "TestPass123", user["password_hash"]
            )
        )
        self.assertFalse(
            self.registration.verify_password(
                "WrongPass123", user["password_hash"]
            )
        )


class ProfileManagementTests(unittest.TestCase):

    def setUp(self):
        self.temp_directory = tempfile.TemporaryDirectory()
        database_path = Path(self.temp_directory.name) / "test_profiles.db"
        self.profile = ProfileManagement(database_path)

        connection = self.profile._connect()

        try:
            cursor = connection.execute(
                """
                INSERT INTO users (name, email, password_hash, role)
                VALUES (?, ?, ?, ?)
                """,
                ("Test User", "test@example.com", "test-hash", "reporter")
            )

            self.user_id = cursor.lastrowid
            self.token = "valid-test-token"

            token_hash = hashlib.sha256(
                self.token.encode("utf-8")
            ).hexdigest()

            expiry = (
                datetime.now(timezone.utc) + timedelta(hours=1)
            ).isoformat()

            connection.execute(
                """
                INSERT INTO auth_tokens (user_id, token_hash, expires_at)
                VALUES (?, ?, ?)
                """,
                (self.user_id, token_hash, expiry)
            )

            connection.commit()

        finally:
            connection.close()

        self.authorization = f"Bearer {self.token}"

    def tearDown(self):
        self.temp_directory.cleanup()

    # UR04 - View My Profile

    def test_authenticated_user_can_view_own_profile(self):
        result = self.profile.view_profile(self.authorization)

        self.assertEqual(result["status"], 200)
        self.assertEqual(result["body"]["id"], self.user_id)
        self.assertEqual(result["body"]["name"], "Test User")
        self.assertEqual(result["body"]["email"], "test@example.com")
        self.assertEqual(result["body"]["role"], "reporter")

    def test_unauthenticated_user_cannot_view_profile(self):
        result = self.profile.view_profile("")

        self.assertEqual(result["status"], 401)

    def test_invalid_token_cannot_view_profile(self):
        result = self.profile.view_profile("Bearer invalid-token")

        self.assertEqual(result["status"], 401)

    def test_expired_token_cannot_view_profile(self):
        expired_token = "expired-test-token"

        token_hash = hashlib.sha256(
            expired_token.encode("utf-8")
        ).hexdigest()

        connection = self.profile._connect()

        try:
            expiry = (
                datetime.now(timezone.utc) - timedelta(hours=1)
            ).isoformat()

            connection.execute(
                """
                INSERT INTO auth_tokens (user_id, token_hash, expires_at)
                VALUES (?, ?, ?)
                """,
                (self.user_id, token_hash, expiry)
            )

            connection.commit()

        finally:
            connection.close()

        result = self.profile.view_profile(
            f"Bearer {expired_token}"
        )

        self.assertEqual(result["status"], 401)

    # UR05 - Update My Profile Name

    def test_authenticated_user_can_update_profile_name(self):
        result = self.profile.update_profile(
            self.authorization,
            {"name": "Updated User"}
        )

        self.assertEqual(result["status"], 200)
        self.assertEqual(result["body"]["name"], "Updated User")

        profile_result = self.profile.view_profile(self.authorization)

        self.assertEqual(
            profile_result["body"]["name"],
            "Updated User"
        )

    def test_profile_name_is_trimmed(self):
        result = self.profile.update_profile(
            self.authorization,
            {"name": "  Updated User  "}
        )

        self.assertEqual(result["status"], 200)
        self.assertEqual(result["body"]["name"], "Updated User")

    def test_blank_profile_name_is_rejected(self):
        result = self.profile.update_profile(
            self.authorization,
            {"name": "   "}
        )

        self.assertEqual(result["status"], 400)

    def test_non_text_profile_name_is_rejected(self):
        result = self.profile.update_profile(
            self.authorization,
            {"name": 123}
        )

        self.assertEqual(result["status"], 400)

    def test_non_json_profile_data_is_rejected(self):
        result = self.profile.update_profile(
            self.authorization,
            None
        )

        self.assertEqual(result["status"], 400)


if __name__ == "__main__":
    unittest.main()
