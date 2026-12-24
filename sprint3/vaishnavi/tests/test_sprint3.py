import importlib
import unittest
from sprint3.vaishnavi.implementation import UR36_Implementation as ur36
from sprint3.vaishnavi.implementation import UR38_Implementation as ur38
from sprint3.vaishnavi.implementation import UR39_Implementation as ur39


class Sprint3Tests(unittest.TestCase):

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

        self.valid_bug = {
            "title": "Login error",
            "description": "Unable to login",
            "severity": "high",
            "priority": "urgent",
            "environment": "Windows 11"
        }

    # UR36 - Authentication Testing

    def test_UR36_TC01_valid_token(self):
        self.assertEqual(
            ur36.validate_token("valid-token")[0], 200
        )

    def test_UR36_TC02_missing_token(self):
        self.assertEqual(
            ur36.validate_token(None)[0], 401
        )

    def test_UR36_TC03_invalid_token(self):
        self.assertEqual(
            ur36.validate_token("wrong-token")[0], 401
        )

    def test_UR36_TC04_expired_token(self):
        self.assertEqual(
            ur36.validate_token("expired-token")[0], 401
        )

    # UR38 - API Input Validation Testing

    def test_UR38_TC01_valid_input(self):
        self.assertEqual(
            ur38.validate_bug_input(self.valid_bug)[0], 200
        )

    def test_UR38_TC02_invalid_json_object(self):
        self.assertEqual(
            ur38.validate_bug_input("Invalid data")[0], 400
        )

    def test_UR38_TC03_missing_title(self):
        data = self.valid_bug.copy()
        del data["title"]

        self.assertEqual(
            ur38.validate_bug_input(data)[0], 400
        )

    def test_UR38_TC04_invalid_data_type(self):
        data = self.valid_bug.copy()
        data["title"] = 123

        self.assertEqual(
            ur38.validate_bug_input(data)[0], 400
        )

    def test_UR38_TC05_invalid_severity(self):
        data = self.valid_bug.copy()
        data["severity"] = "unknown"

        self.assertEqual(
            ur38.validate_bug_input(data)[0], 400
        )

    def test_UR38_TC06_invalid_priority(self):
        data = self.valid_bug.copy()
        data["priority"] = "unknown"

        self.assertEqual(
            ur38.validate_bug_input(data)[0], 400
        )

    def test_UR38_TC07_invalid_environment(self):
        data = self.valid_bug.copy()
        data["environment"] = 123

        self.assertEqual(
            ur38.validate_bug_input(data)[0], 400
        )

    # UR39 - Project Data Isolation Testing

    def test_UR39_TC01_project_A_bugs(self):
        self.assertEqual(
            ur39.list_project_bugs(1),
            [(1, "Login error")]
        )

    def test_UR39_TC02_project_B_bugs(self):
        self.assertEqual(
            ur39.list_project_bugs(2),
            [(2, "Payment error")]
        )

    def test_UR39_TC03_correct_project_access(self):
        self.assertEqual(
            ur39.get_bug(1, 1)[0], 200
        )

    def test_UR39_TC04_cross_project_access(self):
        self.assertEqual(
            ur39.get_bug(1, 2)[0], 404
        )

    def test_UR39_TC05_cross_project_update(self):
        self.assertEqual(
            ur39.update_bug(1, 2, "Changed title")[0],
            404
        )

    def test_UR39_TC06_add_comment(self):
        self.assertEqual(
            ur39.add_comment(1, 1, "Additional comment")[0],
            201
        )

    def test_UR39_TC07_correct_project_comments(self):
        status, comments = ur39.list_comments(1, 1)

        self.assertEqual(status, 200)
        self.assertIn(("Bug confirmed",), comments)

    def test_UR39_TC08_cross_project_comments(self):
        self.assertEqual(
            ur39.list_comments(2, 1)[0], 404
        )

    def test_UR39_TC09_project_B_unchanged(self):
        self.assertEqual(
            ur39.list_project_bugs(2),
            [(2, "Payment error")]
        )

    @classmethod
    def tearDownClass(cls):
        ur36.connection.close()
        ur39.connection.close()


if __name__ == "__main__":
    unittest.main(verbosity=2)