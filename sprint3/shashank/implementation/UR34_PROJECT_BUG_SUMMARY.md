# UR34 — View a Project Bug Summary

## Requirement
As a Project Manager, view a summary of bugs by status and severity. The response must provide total bugs and counts by status and severity, including zero counts when no bugs exist.

## Implementation
The API exposes `GET /projects/<project_id>/reports/summary`. It authenticates the caller and checks project membership before calculating the total number of bugs and grouped counts. The response always includes the supported status keys (`new`, `in_progress`, `resolved`, `closed`) and severity keys (`low`, `medium`, `high`, `critical`), initialised to zero and then populated with database counts.

## Acceptance evidence
Automated tests verify an empty project's zero-valued buckets and verify that a bug's status and severity are counted correctly. See `sprint3/shashank/tests/test_sprint3_shashank.py`.
