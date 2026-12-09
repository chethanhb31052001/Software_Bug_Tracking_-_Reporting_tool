# Test Plan – Shashank's Assigned User Stories

## 1. Scope and acceptance criteria
This plan covers the six assigned stories described in `USER_REQUIREMENTS.md`:
- UR02 Sign in: valid credentials return an access token; invalid credentials are rejected.
- UR08 View a project: members can view; non-members and unknown projects are rejected.
- UR11 Add a project member: creator can add an existing non-member; unknown users and duplicate memberships are rejected.
- UR15 Include reproduction steps: report stores supplied steps.
- UR16 Include expected and actual results: report stores both values.
- UR19 Set bug priority: only supported priority values are accepted.

## 2. Test cases
| Test ID | Story | Type | Test input / precondition | Expected result |
|---|---|---|---|---|
| TC02-01 | UR02 | Positive | Registered user supplies correct email and password | Authentication succeeds and an access token is returned |
| TC02-02 | UR02 | Negative | Registered email with incorrect password | Authentication is rejected; no token is issued |
| TC02-03 | UR02 | Negative | Unknown email and password | Authentication is rejected; no token is issued |
| TC08-01 | UR08 | Positive | Authenticated project member requests an existing project | Project details are returned |
| TC08-02 | UR08 | Negative/security | Authenticated non-member requests the project | Access is denied |
| TC08-03 | UR08 | Negative | Request references an unknown project | Request is rejected/not found |
| TC11-01 | UR11 | Positive | Project creator adds an existing user who is not yet a member | Membership is created |
| TC11-02 | UR11 | Negative | Creator attempts to add an unknown user | Request is rejected; no membership is created |
| TC11-03 | UR11 | Negative | Creator attempts to add an existing member again | Duplicate membership is rejected; no duplicate row is created |
| TC15-01 | UR15 | Positive | Submit bug report with reproduction steps | Supplied reproduction steps are persisted and retrievable |
| TC15-02 | UR15 | Data validation | Submit report with empty/missing steps | Follow the agreed API validation rule; acceptance text only requires storing supplied steps, so requiredness must be clarified before asserting rejection |
| TC16-01 | UR16 | Positive | Submit report with expected and actual results | Both values are persisted and retrievable without being swapped |
| TC16-02 | UR16 | Data validation | Submit report with one result omitted | Verify the documented API rule; acceptance text requires storing both, but does not explicitly define omission handling |
| TC19-01 | UR19 | Positive | Set priority to each supported priority enum value | Each supported value is accepted and stored |
| TC19-02 | UR19 | Negative | Set priority to an unsupported value | Request is rejected; stored priority remains unchanged |
| TC19-03 | UR19 | Negative | Set priority to null or wrong data type | Request is rejected if the API schema defines priority as a required enum; confirm schema |

## 3. Test execution evidence currently available
The individual reference implementation previously submitted in `sprint1/shashank/` and `sprint2/shashank/` has a recorded run of 13 Sprint 1 tests and 11 Sprint 2 tests, all reported passing in the saved terminal output. Those tests are evidence for the **individual reference implementation only**. They are not evidence that these tests ran against the shared application.

The latest uploaded repository ZIP contains empty shared application modules under `src/bug_tracker/` and empty shared test modules under `tests/`. Therefore the shared application's six assigned user stories cannot currently be executed or marked as passed from this ZIP.

## 4. Defect log / execution status
| Test group | Status | Defect / observation |
|---|---|---|
| UR02, UR08, UR11 individual reference tests | Previously recorded passing in individual test-run evidence | Shared application execution not demonstrated |
| UR15, UR16, UR19 individual reference tests | Previously recorded passing in individual test-run evidence | Shared application execution not demonstrated |
| Shared application test suite | Not executed | Shared `.py` source and test files in latest ZIP are zero bytes |

No product defect should be reported as discovered merely because source files are empty in this ZIP; this is a repository evidence/integration gap requiring team confirmation.

## 5. Recommended execution procedure
1. Obtain the team's current non-empty shared source and test baseline.
2. Configure the required environment and test database.
3. Execute each test case against the application/API and capture command output or screenshots.
4. Record actual result, pass/fail, date, tester, build/commit and defect ID.
5. Re-test fixes and retain regression evidence.

**Status: test design completed; shared-application execution pending.**
