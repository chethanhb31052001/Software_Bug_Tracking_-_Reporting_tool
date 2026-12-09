# Team Implementation and Testing Evidence Review

## 1. Review scope
This review assesses the latest supplied repository ZIP for the Software Bug Tracking and Reporting Tool, with attention to the project structure, assigned stories, implementation evidence and tests. It is a static evidence review of the ZIP snapshot, not a live review of GitHub branches or a demonstration of a running application.

## 2. Evidence reviewed
- `README.md`
- `USER_REQUIREMENTS.md` (40 user stories, UR01–UR40)
- `docs/cmmi_level_2/03_project_planning/project_planning.md`
- `docs/cmmi_level_2/03_project_planning/planning_evidence.md`
- Sprint 1 and Sprint 2 member documentation present in the ZIP
- Shared `src/bug_tracker/` and `tests/` directory contents

## 3. Positive observations
1. Requirements are organised into 40 user stories with acceptance criteria and suggested story points.
2. Planning documentation records three sprints, 109 planned story points and allocation across four team members.
3. The planning evidence identifies the project language and tools as Python, PyCharm, GitHub and GitHub Projects.
4. The repository has separate locations for source code, tests, sprint evidence and CMMI Level 2 documentation.
5. Shashank's individual branch contribution includes separate Sprint 1 and Sprint 2 implementation, test and results folders; its saved test-run evidence records 13 and 11 passing tests respectively.

## 4. Findings and gaps
| ID | Finding | Evidence / impact | Recommended action | Status |
|---|---|---|---|---|
| R-01 | Shared application source files are empty in the supplied ZIP | `src/bug_tracker/__init__.py`, `bug.py`, `bug_manager.py`, `main.py`, `report_manager.py` are 0 bytes; application behaviour cannot be reviewed | Confirm correct shared branch/commit and restore the current implementation files | Open – team confirmation required |
| R-02 | Shared test files are empty in the supplied ZIP | `tests/__init__.py`, `test_bug.py`, `test_bug_manager.py`, `test_report_manager.py` are 0 bytes | Restore tests, execute them and retain full test output | Open |
| R-03 | Individual reference tests are not integrated shared-app tests | Individual test evidence is separate from the empty shared modules | Integrate/port the required behaviour and tests; execute against shared app | Open |
| R-04 | Planning evidence lists PERT and COCOMO as outstanding | `planning_evidence.md` explicitly lists these as outstanding | Add validated calculations and team-approved inputs | In progress; preliminary models prepared separately |
| R-05 | No live demonstration or reviewer sign-off is present in the ZIP | Static files do not establish that the application runs or that all team members reviewed it | Capture a dated demonstration, reviewer names, reviewed commit, findings and approvals | Open |

## 5. Assigned story review checklist
| Story | Acceptance focus | Evidence status in supplied ZIP |
|---|---|---|
| UR02 Sign in | Valid credentials issue token; invalid credentials rejected | Individual reference tests recorded; shared implementation not verifiable |
| UR08 View a project | Member allowed; non-member/unknown project rejected | Individual reference tests recorded; shared implementation not verifiable |
| UR11 Add a project member | Existing non-member added; unknown/duplicate rejected | Individual reference tests recorded; shared implementation not verifiable |
| UR15 Reproduction steps | Steps stored | Individual reference tests recorded; shared implementation not verifiable |
| UR16 Expected/actual results | Both values stored | Individual reference tests recorded; shared implementation not verifiable |
| UR19 Bug priority | Supported priority values only | Individual reference tests recorded; shared implementation not verifiable |

## 6. Review conclusion
The repository demonstrates useful requirements, planning and individual contribution documentation. However, the supplied latest ZIP does not contain executable shared application code or executable shared test cases, so the shared implementation cannot be approved as functionally verified on this evidence alone. The individual reference implementation's recorded test results should be retained as individual evidence, but must not be presented as integration or system-test results.

## 7. Actions required before closing review
1. Team confirms the correct shared application commit and provides non-empty source and test files.
2. Run the full shared test suite and capture output, including failures and coverage if required.
3. Demonstrate the six assigned stories against the shared application.
4. Record a team review meeting or asynchronous review with reviewer names, date, commit hash, comments and resolutions.
5. Update this document with actual outcomes and attach genuine screenshots/logs.

**Review status: static review completed; functional integration, live demonstration and team sign-off remain pending.**
