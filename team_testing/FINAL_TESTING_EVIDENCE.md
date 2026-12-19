# Final Team Testing Evidence and Coverage Summary

## 1. Purpose

This document consolidates the testing activities performed by the team against the integrated Software Bug Tracking and Reporting application.

The integrated application code is maintained in `src/main.py`.

Individual testing evidence remains in the respective team members' sprint folders. This document records team-level testing only.

## 2. Team Black-box Testing

- **Tests passed:** 57
- **Failures:** 0
- **Evidence:** `team_testing/results/TEAM_BLACK_BOX_TEST_RUN.txt`

The black-box tests cover application functionality, input validation, authentication, project operations, bug management and defect regression scenarios.

## 3. Team White-box Testing

- **Tests passed:** 57
- **Statement coverage:** 94%
- **Statements:** 743
- **Missed statements:** 34
- **Branches:** 306
- **Partial branches:** 34
- **Evidence:** `team_testing/white_box/TEAM_WHITE_BOX_TESTING.md`

The measured coverage is 94%. The remaining uncovered statements and partial branches are acknowledged.

## 4. Team Symbolic Execution

- **Tool:** CrossHair 0.0.118
- **Target:** Password verification in the integrated application.
- **Report:** `team_testing/symbolic_execution/TEAM_SYMBOLIC_EXECUTION_REPORT.md`
- **Execution record:** `team_testing/results/TEAM_SYMBOLIC_EXECUTION_RUN.txt`

Symbolic execution explored application paths and checked documented postconditions. Some paths remained unresolved or could not satisfy their preconditions. The result is therefore recorded as partial symbolic verification, not complete application-wide verification.

## 5. Team Concolic Testing

- **Target function:** `verify_password(password, stored_hash)`
- **Tool:** Python concolic test harness and Z3.
- **Report:** `team_testing/concolic_testing/TEAM_CONCOLIC_TESTING_REPORT.md`
- **Execution record:** `team_testing/results/TEAM_CONCOLIC_TEST_RUN.txt`

The team performed targeted concolic testing using a concrete input and a Z3-generated alternative input. The alternative input successfully exercised the opposite hash-separator condition.

This demonstrates targeted path flipping, not complete concolic coverage of the application.

## 6. Integrated Regression Testing

The integrated application underwent regression testing after the team implementations were integrated.

- **Repository commit:** `bb3add1`
- **Execution date:** 15 December 2026
- **Tests passed:** 416
- **Failures:** 0
- **Errors:** 0
- **Evidence:** `sprint3/kalyan/integration/FINAL_REGRESSION_RUN.txt`

## 7. Summary

| Testing activity | Recorded result |
|---|---|
| Team black-box testing | 57 passed |
| Team white-box testing | 57 passed; 94% coverage |
| Team symbolic execution | Partial symbolic verification |
| Team concolic testing | Targeted path flipping successful |
| Integrated regression testing | 416 passed; 0 failures; 0 errors |

These results represent separate testing activities and are not added together because their test scopes may overlap.

## 8. Conclusion

The team performed black-box, white-box, symbolic and concolic testing, followed by integrated regression testing of the application.

The results, coverage measurements, execution records and limitations are documented above. The original supporting reports and logs remain in their existing locations under `team_testing` and the integration evidence folder.

This document provides a single reference for the team's testing evidence without duplicating individual members' testing records.