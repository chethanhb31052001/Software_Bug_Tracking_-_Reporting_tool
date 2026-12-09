"""Sprint 2 implementation for UR15, UR16 and UR19."""
from __future__ import annotations
from dataclasses import dataclass
from typing import Optional


class ValidationError(ValueError):
    """Invalid bug-report data or unsupported priority."""


class AccessDenied(PermissionError):
    """Caller is not authorised to perform the requested operation."""


SUPPORTED_PRIORITIES = frozenset({'low', 'medium', 'high', 'critical'})


@dataclass
class BugReport:
    bug_id: str
    project_id: str
    reporter_id: str
    title: str
    description: str
    reproduction_steps: Optional[str] = None
    expected_result: Optional[str] = None
    actual_result: Optional[str] = None
    priority: str = 'medium'


class BugReportService:
    """In-memory service for the assigned bug-report fields."""
    def __init__(self):
        self._reports: dict[str, BugReport] = {}

    def create_report(self, bug_id: str, project_id: str, reporter_id: str,
                      title: str, description: str,
                      reproduction_steps: Optional[str] = None,
                      expected_result: Optional[str] = None,
                      actual_result: Optional[str] = None) -> BugReport:
        for field_name, value in (('bug_id', bug_id), ('project_id', project_id),
                                  ('reporter_id', reporter_id), ('title', title),
                                  ('description', description)):
            if not isinstance(value, str) or not value.strip():
                raise ValidationError(f'{field_name} is required.')
        if bug_id in self._reports:
            raise ValidationError('Bug ID already exists.')
        for field_name, value in (('reproduction_steps', reproduction_steps),
                                  ('expected_result', expected_result),
                                  ('actual_result', actual_result)):
            if value is not None and not isinstance(value, str):
                raise ValidationError(f'{field_name} must be text.')
        report = BugReport(bug_id, project_id, reporter_id, title.strip(),
                           description.strip(),
                           reproduction_steps.strip() if reproduction_steps is not None else None,
                           expected_result.strip() if expected_result is not None else None,
                           actual_result.strip() if actual_result is not None else None)
        self._reports[bug_id] = report
        return report

    def update_report_fields(self, bug_id: str, *,
                             reproduction_steps: Optional[str] = None,
                             expected_result: Optional[str] = None,
                             actual_result: Optional[str] = None) -> BugReport:
        report = self._reports.get(bug_id)
        if report is None:
            raise ValidationError('Bug report does not exist.')
        for field_name, value in (('reproduction_steps', reproduction_steps),
                                  ('expected_result', expected_result),
                                  ('actual_result', actual_result)):
            if value is not None and not isinstance(value, str):
                raise ValidationError(f'{field_name} must be text.')
            if value is not None:
                setattr(report, field_name, value.strip())
        return report

    def set_priority(self, bug_id: str, priority: str, actor_role: str) -> BugReport:
        report = self._reports.get(bug_id)
        if report is None:
            raise ValidationError('Bug report does not exist.')
        if actor_role != 'project_manager':
            raise AccessDenied('Only a Project Manager can set bug priority.')
        if not isinstance(priority, str) or priority.strip().lower() not in SUPPORTED_PRIORITIES:
            raise ValidationError(f'Priority must be one of: {", ".join(sorted(SUPPORTED_PRIORITIES))}.')
        report.priority = priority.strip().lower()
        return report

    def get_report(self, bug_id: str) -> BugReport:
        try:
            return self._reports[bug_id]
        except KeyError as exc:
            raise ValidationError('Bug report does not exist.') from exc
