"""Executable unittest coverage for Shashank's Sprint 2 user stories."""
import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'implementation'))
from bug_reporting import BugReportService, ValidationError, AccessDenied


class Sprint2Tests(unittest.TestCase):
    def setUp(self):
        self.service = BugReportService()
        self.report = self.service.create_report(
            'BUG-001', 'PROJECT-1', 'reporter-1', 'Login fails',
            'The login page returns an error.',
            reproduction_steps='1. Open login 2. Enter valid credentials',
            expected_result='User is signed in', actual_result='Error is displayed')

    # UR15 — Include reproduction steps
    def test_ur15_reproduction_steps_are_stored(self):
        self.assertIn('Open login', self.report.reproduction_steps)

    def test_ur15_steps_can_be_updated(self):
        updated = self.service.update_report_fields('BUG-001',
            reproduction_steps='1. Navigate to /login')
        self.assertEqual(updated.reproduction_steps, '1. Navigate to /login')

    def test_ur15_non_text_steps_rejected(self):
        with self.assertRaises(ValidationError):
            self.service.update_report_fields('BUG-001', reproduction_steps=['step'])

    # UR16 — Include expected and actual results
    def test_ur16_both_results_are_stored(self):
        report = self.service.get_report('BUG-001')
        self.assertEqual(report.expected_result, 'User is signed in')
        self.assertEqual(report.actual_result, 'Error is displayed')

    def test_ur16_results_can_be_updated_independently(self):
        report = self.service.update_report_fields('BUG-001', actual_result='Dashboard appears')
        self.assertEqual(report.expected_result, 'User is signed in')
        self.assertEqual(report.actual_result, 'Dashboard appears')

    def test_ur16_non_text_result_rejected(self):
        with self.assertRaises(ValidationError):
            self.service.update_report_fields('BUG-001', expected_result=42)

    # UR19 — Set bug priority
    def test_ur19_project_manager_can_set_supported_priority(self):
        report = self.service.set_priority('BUG-001', 'HIGH', 'project_manager')
        self.assertEqual(report.priority, 'high')

    def test_ur19_all_supported_priorities_accepted(self):
        for priority in ('low', 'medium', 'high', 'critical'):
            with self.subTest(priority=priority):
                self.assertEqual(self.service.set_priority('BUG-001', priority,
                    'project_manager').priority, priority)

    def test_ur19_unsupported_priority_rejected(self):
        with self.assertRaises(ValidationError):
            self.service.set_priority('BUG-001', 'urgent', 'project_manager')

    def test_ur19_non_manager_cannot_set_priority(self):
        with self.assertRaises(AccessDenied):
            self.service.set_priority('BUG-001', 'high', 'reporter')

    def test_ur19_unknown_bug_rejected(self):
        with self.assertRaises(ValidationError):
            self.service.set_priority('MISSING', 'high', 'project_manager')


if __name__ == '__main__':
    unittest.main(verbosity=2)
