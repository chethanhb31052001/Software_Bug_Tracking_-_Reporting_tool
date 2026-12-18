# Sprint 3 Individual Contributions — Shashank

## Assigned scope
UR31 (search bugs by text), UR34 (project bug summary), and UR40 (user account and role administration).

## Delivered work in this change set
- Reviewed the existing Flask/SQLite application and identified existing UR31 and UR34 endpoints.
- Hardened UR31 text matching to search titles and descriptions case-insensitively with literal input handling.
- Completed UR34 summary output so every supported status and severity is present, including zero counts.
- Implemented UR40 administrator-only account listing, account creation, account updates, role changes and deactivation.
- Added administrator authentication checks, role validation, last-administrator safeguards, token revocation on deactivation, and login blocking for inactive accounts.
- Added automated acceptance tests and story-level implementation documentation.

## Verification status
See `results/SPRINT3_TEST_RESULTS.md` and `results/SPRINT3_PYTHON_TEST_RUN.txt`. Test results must be regenerated after any subsequent code changes.
