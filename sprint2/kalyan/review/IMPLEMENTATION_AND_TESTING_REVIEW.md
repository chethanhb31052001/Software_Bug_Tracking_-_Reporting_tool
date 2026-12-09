# Implementation and Testing Evidence Review – Kalyan

**Module:** CO7095 Software Measurement and QA
**Contributor:** Kalyan
**Sprint:** Sprint 2 (24 November – 14 December 2026)
**Related issue:** S2-20 Review Team Implementation and Testing Evidence
**Review date:** 9 December 2026

## 1. Review Scope

This review covers the implementation and testing evidence for my Sprint 1 and Sprint 2 user stories (UR14, UR18, UR20, UR21, UR22, UR23, UR24, UR25, UR26). It checks:

- the shared Flask application routes for these stories and the shared `test_main.py` suite
- my individual modules and tests in `sprint1/kalyan/` and `sprint2/kalyan/`
- consistency with the other team members' evidence: Chethan (`sprint1/chethan/`, `sprint2/chethan/`, merged in PR #42 and #43) and Shashank (`sprint1/shashank/`, `sprint2/shashank/`, open PR #41)

## 2. Evidence Reviewed

- Shared Flask `main.py` routes: `create_bug`, `list_project_bugs`, `get_bug`, `edit_bug`, `update_bug_status`, `assign_bug`
- Shared `test_main.py` (49 tests, all passed on 9 December 2026)
- `sprint1/kalyan/` and `sprint2/kalyan/` implementation, tests and results
- `USER_REQUIREMENTS.md` and `docs/cmmi_level_2/01_requirements_management/requirements_management.md`

## 3. Positive Observations

1. All nine stories are implemented in the shared routes and in individual modules.
2. All SQL statements use parameters, and every route checks project membership.
3. Bugs are always selected by both bug ID and project ID, so one project's bugs cannot be read or changed through another project.
4. Status history is written only for genuine status changes.
5. 53 individual tests pass with 100% statement and branch coverage of my modules.

## 4. Findings

| ID | Finding | Evidence / impact | Action taken or recommended | Status |
|---|---|---|---|---|
| R-K01 | Shared `create_bug()` returns HTTP 500 for non-text optional fields (DEF-01) | A list, object or `null` in `reproduction_steps` caused a database error | Fixed in `bug_reporting.py`; tested by `test_non_text_optional_fields_are_rejected`; same fix recommended for the shared route | Fixed individually; shared fix recommended |
| R-K02 | Shared tests did not check that resolved/closed titles can be reused (UR23) | Acceptance criterion untested | Added `test_resolved_bug_title_can_be_reused` and `test_closed_bug_title_can_be_reused` | Closed |
| R-K03 | Shared tests did not check that the same status adds no history row (UR25) | Acceptance criterion untested | Added `test_same_status_does_not_add_history` | Closed |
| R-K04 | Shared tests did not reach the 403/404 branches of my routes | 11 uncovered lines in my shared routes | Each condition tested individually (see `coverage/TEST_COVERAGE_EVIDENCE.md`) | Closed |
| R-K05 | UR26 says "As a Project Manager", but any project member can assign a bug | Story wording and behaviour differ | Team to add a role check or reword the story to "project member" | Open – team decision |
| R-K06 | `requirements_management.md` lists UR14–UR26 as "Source code inspected; testing pending" | Status is out of date | Update the status to "Implemented and tested" with links to `sprint1/kalyan/` and `sprint2/kalyan/` | Open – documentation update |
| R-K07 | Priority values differ between modules | The shared Flask app and my modules accept `low`, `normal`, `high`, `urgent`; Shashank's UR19 module (PR #41) accepts `low`, `medium`, `high`, `critical`. A bug could be valid in one and rejected in the other | Team to agree one priority list and use it in all modules | Open – team decision |

## 5. Review Checklist for My Stories

| Story | Acceptance focus | Evidence status |
|---|---|---|
| UR14 Submit a bug report | Valid report stored; invalid input and non-members rejected | Implemented and tested (8 tests) |
| UR18 Set bug severity | Only supported severities; default `medium` | Implemented and tested (5 tests) |
| UR20 View project bugs | Members see only their project's bugs | Implemented and tested (4 tests) |
| UR21 View a bug report | Details returned; missing bug 404 | Implemented and tested (4 tests) |
| UR22 Edit a bug report | Supported fields updated; invalid input rejected | Implemented and tested (9 tests) |
| UR23 Prevent duplicate open bugs | Open duplicates rejected; resolved/closed reusable | Implemented and tested (8 tests) |
| UR24 Change a bug's status | Supported statuses only | Implemented and tested (5 tests) |
| UR25 Record status history | Genuine changes recorded; no duplicates | Implemented and tested (3 tests) |
| UR26 Assign a bug | Members only; invalid IDs rejected | Implemented and tested (7 tests) |

## 6. Conclusion

The implementation and testing evidence for my nine Sprint 1 and Sprint 2 stories is complete. One defect (DEF-01) was found and fixed in the individual module, and three gaps in the shared test suite were closed with new individual tests. Three items (R-K05, R-K06 and R-K07) need a team decision or documentation update.

**Review status: completed for my stories; R-K05, R-K06 and R-K07 open for the team.**
