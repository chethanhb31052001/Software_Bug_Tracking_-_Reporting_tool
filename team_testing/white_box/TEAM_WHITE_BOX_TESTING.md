# Team White-Box Testing Report

## 1. Purpose

White-box testing was performed to examine the internal implementation of the integrated Software Bug Tracking and Reporting Tool. The testing measured statement coverage and branch coverage to identify which parts of the application code were exercised by the test suite.

## 2. Testing approach

The existing team test suite was executed using the Python Coverage tool with branch measurement enabled.

The tests were run against the integrated application in:

`src/bug_tracker/main.py`

Command used:

```powershell
coverage run --branch --data-file=team_testing/results/.coverage_whitebox -m unittest discover -s tests
```

## 3. Test execution result

- Total tests executed: 57
- Tests passed: 57
- Test failures: 0
- Test errors: 0

Execution result: **PASS**

## 4. Coverage results

The coverage report was generated using:

```powershell
coverage report --data-file=team_testing/results/.coverage_whitebox --include="src/bug_tracker/*"
```

| Coverage metric | Result |
|---|---:|
| Statements | 743 |
| Missed statements | 34 |
| Branches | 306 |
| Partial branches | 34 |
| Total coverage | 94% |

The report measured 94% coverage for the integrated application. The missed statements and partial branches identify areas that were not fully exercised by this test run and may require additional tests.

## 5. Evidence locations

- Test suite: `tests/`
- Integrated application: `src/bug_tracker/main.py`
- Coverage data: `team_testing/results/.coverage_whitebox`
- Black-box execution evidence: `team_testing/results/TEAM_BLACK_BOX_TEST_RUN.txt`

## 6. Conclusion

The team successfully executed 57 tests with branch coverage measurement enabled. The integrated application achieved 94% coverage according to the generated Coverage report. This provides measurable evidence of the extent to which the application statements and decision branches were exercised during the test run.