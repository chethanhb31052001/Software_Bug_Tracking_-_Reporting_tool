# Team Test Coverage and Testing Evidence – Sprint 1 and Sprint 2

**Module:** CO7095 Software Measurement and QA
**Prepared by:** Kalyan
**Related issue:** S2-19 Consolidate Test Coverage and Testing Evidence (#37)
**Sprint:** Sprint 2 (24 November – 14 December 2026)
**Test run date:** 12 December 2026 (all suites re-run on the latest `main`, commit `148104c`)

## 1. Purpose and scope

This document brings together the testing evidence of all four team members for the **27 user requirements planned for Sprint 1 and Sprint 2**. It covers:

1. the individual test suites in `sprint1/<member>/tests/` and `sprint2/<member>/tests/`;
2. the shared application test suite `test_main.py`;
3. a new **team acceptance test suite**, `test_team_acceptance.py` (in this folder), which tests the acceptance criteria of every one of the 27 requirements against the shared Flask application (`main.py`).

The full console output is in `TEAM_TEST_RUN.txt` in this folder.

## 2. Test execution summary

### 2.1 Individual member suites

| Member | Sprint | Command (run from the repository root) | Tests | Passed | Failed |
|---|---|---|---:|---:|---:|
| Chethan | 1 | `python -m unittest sprint1.chethan.tests.test_sprint1` | 15 | 15 | 0 |
| Chethan | 2 | `python -m unittest sprint2.chethan.tests.test_sprint2` | 13 | 13 | 0 |
| Shashank | 1 | `python -m unittest discover -s sprint1/shashank/tests -t .` | 13 | 13 | 0 |
| Shashank | 2 | `python -m unittest discover -s sprint2/shashank/tests -t .` | 11 | 11 | 0 |
| Vaishnavi | 1 | `python -m unittest sprint1/vaishnavi/tests/test_sprint1.py` | 19 | 19 | 0 |
| Vaishnavi | 2 | `python -m unittest sprint2/vaishnavi/tests/test_sprint2.py` | 21 | 21 | 0 |
| Kalyan | 1 | `python -m unittest sprint1.kalyan.tests.test_sprint1` | 30 | 30 | 0 |
| Kalyan | 2 | `python -m unittest sprint2.kalyan.tests.test_sprint2` | 23 | 23 | 0 |
| **Total** | | | **145** | **145** | **0** |

### 2.2 Shared application suites

| Suite | Tests | Passed | Failed |
|---|---:|---:|---:|
| `test_main.py` (shared suite) | 49 | 49 | 0 |
| `test_team_acceptance.py` (new, this issue) | 60 | 60 | 0 |
| **Total** | **109** | **109** | **0** |

**All 254 tests pass (145 individual + 109 shared).**

## 3. Coverage of the shared application (`main.py`)

Command: `python -m coverage run --branch --source=main -m unittest test_main test_team_acceptance`

| Measurement | `test_main.py` only | `test_main.py` + team acceptance tests |
|---|---:|---:|
| Statements covered | 701 / 735 (95.4%) | 709 / 735 (96.5%) |
| Branches covered | 266 / 300 (88.7%) | 275 / 300 (91.7%) |
| Coverage.py combined figure | 93% | 95% |

The team acceptance tests reached 8 more statements and 9 more branches: the non-member (403) checks when listing bugs, listing members, viewing a project and exporting (lines 420, 900, 1333, 1363); the not-found (404) checks for a missing bug and a missing project (lines 715, 1324); the non-creator check when updating a project (line 1278); the invalid-priority search filter (line 925); and the "same status, no history" branch of `update_bug_status` (489→498).

**Remaining uncovered statements (26):** most are the "not a project member" (403) and "bug not found" (404) branches of routes for Sprint 3 stories (comments, search, summary, assigned-to-me, member removal: UR13, UR27–UR32, UR34, UR36–UR37), plus the `app.run` lines (1397–1398) used only when the server is started directly. None of them belongs only to a Sprint 1 or Sprint 2 acceptance criterion.

## 4. Requirement-to-test map (all Sprint 1 and Sprint 2 requirements)

"Team" refers to the test class of the same name in `test_team_acceptance.py`; the number in brackets is its test count.

### 4.1 Sprint 1

| Req. | Story | Owner | Individual evidence | Shared `test_main.py` tests | Team acceptance tests | Status |
|---|---|---|---|---|---|---|
| UR01 | Register an account | Chethan | `sprint1/chethan/tests` | `test_user_registration_rejects_invalid_input`, `test_duplicate_email_is_rejected`, `test_registration_and_login_reject_invalid_inputs` | `UR01RegisterAccount` (3): valid registration, 4 invalid inputs, case-insensitive duplicate | Covered |
| UR02 | Sign in | Shashank | `sprint1/shashank/tests` | `test_user_can_log_in_with_correct_password`, `test_login_rejects_wrong_password` | `UR02SignIn` (2): token returned; wrong password and unknown email rejected | Covered |
| UR03 | Sign out | Vaishnavi | `sprint1/vaishnavi/tests` | `test_user_can_log_out`, `test_password_and_logout_error_cases` | `UR03SignOut` (3): token revoked; already-revoked and unknown tokens rejected | Covered |
| UR04 | View my profile | Chethan | `sprint1/chethan/tests` | `test_user_can_view_and_update_own_profile` | `UR04ViewProfile` (2): profile returned without password hash; no login rejected | Covered |
| UR05 | Update my profile name | Chethan | `sprint1/chethan/tests` | `test_user_can_view_and_update_own_profile`, `test_search_filters_and_profile_validation` | `UR05UpdateProfileName` (2): name saved; blank, number and null rejected | Covered |
| UR07 | Create a project | Vaishnavi | `sprint1/vaishnavi/tests` | `test_project_creation_requires_login`, `test_project_creation_rejects_invalid_inputs`, `test_duplicate_project_name_is_rejected` | `UR07CreateProject` (2): creator becomes member; duplicate name rejected | Covered |
| UR08 | View a project | Shashank | `sprint1/shashank/tests` | `test_member_can_view_project_and_project_list` | `UR08ViewProject` (3): member can view; non-member 403; unknown project 404 | Covered |
| UR11 | Add a project member | Shashank | `sprint1/shashank/tests` | `test_creator_can_add_and_list_project_member`, `test_project_member_add_error_cases` | `UR11AddProjectMember` (2): creator adds user; unknown user 404, duplicate 409 | Covered |
| UR12 | List project members | Vaishnavi | `sprint1/vaishnavi/tests` | `test_creator_can_add_and_list_project_member` | `UR12ListProjectMembers` (2): members listed; non-member 403 | Covered |
| UR14 | Submit a bug report | Kalyan | `sprint1/kalyan/tests` | `test_project_member_can_submit_bug`, `test_non_member_cannot_submit_bug`, `test_bug_creation_validation_cases` | `UR14SubmitBugReport` (3): report created as `new`; blank fields rejected; non-member 403 | Covered |
| UR18 | Set bug severity | Kalyan | `sprint1/kalyan/tests` | `test_bug_creation_rejects_invalid_severity`, `test_bug_edit_validation_cases` | `UR18SetBugSeverity` (3): all 4 severities accepted; default `medium`; unsupported rejected | Covered |
| UR20 | View project bugs | Kalyan | `sprint1/kalyan/tests` | `test_project_member_can_list_bugs` | `UR20ViewProjectBugs` (2): only this project's bugs; non-member 403 | Covered |
| UR21 | View a bug report | Kalyan | `sprint1/kalyan/tests` | `test_member_can_view_and_edit_bug_details` | `UR21ViewBugReport` (2): details returned; missing bug 404 | Covered |
| UR22 | Edit a bug report | Kalyan | `sprint1/kalyan/tests` | `test_member_can_view_and_edit_bug_details`, `test_bug_edit_rejects_empty_title`, `test_bug_edit_rejects_unknown_fields`, `test_bug_edit_validation_cases` | `UR22EditBugReport` (2): fields updated; unsupported field and invalid values rejected | Covered |

### 4.2 Sprint 2

| Req. | Story | Owner | Individual evidence | Shared `test_main.py` tests | Team acceptance tests | Status |
|---|---|---|---|---|---|---|
| UR06 | Protect account passwords | Chethan | `sprint2/chethan/tests` | `test_password_and_logout_error_cases`, login tests | `UR06ProtectPasswords` (3): stored as salted hash, no plain text; different salt each time; correct and wrong passwords verified | Covered |
| UR09 | List my projects | Chethan | `sprint2/chethan/tests` | `test_member_can_view_project_and_project_list` | `UR09ListMyProjects` (2): only my projects; empty list when none | Covered |
| UR10 | Update a project | Chethan | `sprint2/chethan/tests` | `test_creator_can_update_project_description`, `test_project_update_rejects_duplicate_name`, `test_project_update_validation_cases` | `UR10UpdateProject` (3): creator renames; non-creator 403; blank and duplicate names rejected | Covered |
| UR15 | Include reproduction steps | Shashank | `sprint2/shashank/tests` | — | `UR15ReproductionSteps` (1): steps stored and returned | Covered (new) |
| UR16 | Include expected and actual results | Shashank | `sprint2/shashank/tests` | — | `UR16ExpectedAndActualResults` (1): both values stored | Covered (new) |
| UR17 | Include the environment | Vaishnavi | `sprint2/vaishnavi/tests` | `test_member_can_view_and_edit_bug_details` (edit only) | `UR17Environment` (1): environment stored on submission | Covered |
| UR19 | Set bug priority | Shashank | `sprint2/shashank/tests` | `test_bug_creation_validation_cases`, `test_bug_edit_validation_cases` | `UR19SetBugPriority` (3): all 4 priorities accepted; default `normal`; unsupported rejected | Covered |
| UR23 | Prevent duplicate open bug reports | Kalyan | `sprint2/kalyan/tests` | `test_duplicate_open_bug_title_is_rejected` | `UR23PreventDuplicates` (3): case-insensitive duplicate returns existing ID; resolved and closed titles reusable; other project allowed | Covered |
| UR24 | Change a bug's status | Kalyan | `sprint2/kalyan/tests` | `test_status_update_rejects_unknown_status`, `test_status_update_returns_404_for_missing_bug` | `UR24ChangeStatus` (2): all 4 statuses saved; unsupported rejected | Covered |
| UR25 | Record status history | Kalyan | `sprint2/kalyan/tests` | `test_status_change_is_recorded_in_history` | `UR25StatusHistory` (2): old/new status and user recorded; same status adds no row | Covered |
| UR26 | Assign a bug to a project member | Kalyan | `sprint2/kalyan/tests` | `test_member_can_assign_and_view_assigned_bug`, `test_bug_assignment_rejects_non_member` | `UR26AssignBug` (2): member assigned; non-member rejected | Covered |
| UR33 | Filter bugs by severity and priority | Vaishnavi | `sprint2/vaishnavi/tests` | `test_search_filters_and_profile_validation`, `test_bug_search_rejects_invalid_severity` | `UR33FilterBySeverityAndPriority` (2): filters return only matching bugs; invalid severity and priority rejected | Covered |
| UR35 | Export bugs to CSV | Vaishnavi | `sprint2/vaishnavi/tests` | `test_member_can_export_bugs_as_csv`, `test_empty_project_csv_contains_headers` | `UR35ExportCsv` (2): CSV type, header and bug row; non-member 403 | Covered |

**Result: all 27 Sprint 1 and Sprint 2 requirements have passing tests for every acceptance criterion.** Before this issue, the shared suite left UR15 and UR16 untested and UR01, UR06, UR07, UR17, UR18, UR19 and UR33 only partly tested (`TEST_EVIDENCE.md`); the team acceptance tests close those gaps.

## 5. Inconsistencies and open defects found while consolidating

| ID | Finding | Evidence | Recommended action | Owner |
|---|---|---|---|---|
| T-01 | The shared application (`main.py`) and `test_main.py` are not in the repository; `src/bug_tracker/main.py` is an empty file. The shared and team acceptance suites therefore cannot be run from a clean clone. | `git ls-files` on `main` | Commit `main.py` and `test_main.py` to the repository root (or `src/bug_tracker/`) | Team (Chethan as repository owner) |
| T-02 | **DEF-01 is still open in the shared app.** `create_bug()` does not check the type of optional fields; sending `"environment": null` returns HTTP 500 (`NOT NULL constraint failed: bugs.environment`). | Manual check, 12 December 2026 | Apply the same text check already used in `sprint1/kalyan/implementation/bug_reporting.py`, then add a test | Team |
| T-03 | **Priority values differ.** The shared app accepts `low/normal/high/urgent` (default `normal`); Shashank's UR19 module accepts `low/medium/high/critical` (default `medium`). The team tests follow the shared app. | `sprint2/shashank/implementation/bug_reporting.py` line 15 | Agree one list (open review item R-K07) | Shashank / team |
| T-04 | Individual suites test each member's own module, not the shared app, so they do not prove the shared routes meet the stories. | Section 2.1 | Keep the team acceptance suite as the end-to-end check for the shared app | Team |
| T-05 | Earlier documents report different shared-suite totals (48 tests in `SYMBOLIC_CONCOLIC_RESEARCH.md`, 49 in `TEST_EVIDENCE.md`). The re-run confirms **49**. | This run | Update the symbolic/concolic document to 49 | Team |

**Status update (15 December 2026):** T-01 and T-02 are fixed. `main.py` and `test_main.py` were committed as `src/bug_tracker/main.py` and `tests/test_main.py`, and DEF-01 was fixed in `create_bug()` (PR #81, issue #64). The team acceptance suite now finds `main.py` itself and runs from the repository root: `python -m unittest sprint2.kalyan.team_testing.test_team_acceptance` (60 tests, all pass). T-03 is still open. Details: `sprint3/kalyan/integration/INTEGRATION_AND_REGRESSION_TESTING.md`, Sections 7 and 8.

## 6. Conclusion

All 254 tests pass: 145 individual tests across the four members and 109 tests on the shared application. The new team acceptance suite tests every acceptance criterion of the 27 Sprint 1 and Sprint 2 requirements and raises the shared application's coverage to 96.5% of statements and 91.7% of branches. Items T-01 to T-03 need team action before the final submission.
