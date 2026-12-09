"""Executable unittest coverage for Shashank's Sprint 1 user stories."""
import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'implementation'))
from project_access import (AuthService, ProjectService, AuthenticationError,
    AccessDenied, NotFoundError, ConflictError, ValidationError)


class Sprint1Tests(unittest.TestCase):
    def setUp(self):
        self.auth = AuthService()
        self.alice = self.auth.add_registered_user('u1', 'alice@example.com', 'Password123!')
        self.bob = self.auth.add_registered_user('u2', 'bob@example.com', 'Password456!')
        self.eve = self.auth.add_registered_user('u3', 'eve@example.com', 'Password789!')
        self.projects = ProjectService(self.auth)
        for user in (self.alice, self.bob, self.eve):
            self.projects.register_known_user(user)
        self.project = self.projects.create_project('p1', 'Bug Tracker', 'u1')
        self.alice_token = self.auth.sign_in('alice@example.com', 'Password123!')
        self.bob_token = self.auth.sign_in('bob@example.com', 'Password456!')

    # UR02 — Sign in
    def test_ur02_valid_credentials_return_token(self):
        token = self.auth.sign_in('ALICE@example.com', 'Password123!')
        self.assertTrue(token)
        self.assertEqual(self.auth.user_for_token(token), 'u1')

    def test_ur02_wrong_password_rejected(self):
        with self.assertRaises(AuthenticationError):
            self.auth.sign_in('alice@example.com', 'wrong-password')

    def test_ur02_unknown_email_rejected(self):
        with self.assertRaises(AuthenticationError):
            self.auth.sign_in('missing@example.com', 'Password123!')

    def test_ur02_malformed_email_rejected(self):
        with self.assertRaises(ValidationError):
            self.auth.sign_in('not-an-email', 'Password123!')

    # UR08 — View a project
    def test_ur08_member_can_view_project(self):
        details = self.projects.view_project(self.alice_token, 'p1')
        self.assertEqual(details['name'], 'Bug Tracker')
        self.assertIn('u1', details['member_ids'])

    def test_ur08_non_member_cannot_view_project(self):
        with self.assertRaises(AccessDenied):
            self.projects.view_project(self.bob_token, 'p1')

    def test_ur08_unknown_project_rejected(self):
        with self.assertRaises(NotFoundError):
            self.projects.view_project(self.alice_token, 'missing')

    def test_ur08_invalid_token_rejected(self):
        with self.assertRaises(AuthenticationError):
            self.projects.view_project('not-a-token', 'p1')

    # UR11 — Add a project member
    def test_ur11_creator_can_add_existing_non_member(self):
        project = self.projects.add_project_member(self.alice_token, 'p1', 'u2')
        self.assertIn('u2', project.member_ids)

    def test_ur11_unknown_user_rejected(self):
        with self.assertRaises(NotFoundError):
            self.projects.add_project_member(self.alice_token, 'p1', 'missing-user')

    def test_ur11_duplicate_membership_rejected(self):
        with self.assertRaises(ConflictError):
            self.projects.add_project_member(self.alice_token, 'p1', 'u1')

    def test_ur11_non_creator_cannot_add_member(self):
        with self.assertRaises(AccessDenied):
            self.projects.add_project_member(self.bob_token, 'p1', 'u3')

    def test_ur11_unknown_project_rejected(self):
        with self.assertRaises(NotFoundError):
            self.projects.add_project_member(self.alice_token, 'missing', 'u2')


if __name__ == '__main__':
    unittest.main(verbosity=2)
