# Sprint 3 – Code Coverage Report

**Module:** CO7095 Software Measurement and QA
**Contributor:** Kalyan
**Sprint:** Sprint 3 (GitHub milestone due 3 January 2027)
**Related issue:** S3-12 Test Assigned User Stories (#62)
**Test execution date:** 14 December 2026
**Environment:** Python 3.13, `unittest`, Coverage.py 7.18

## 1. Scope

Coverage was measured with Coverage.py on my Sprint 3 implementation package `sprint3/kalyan/implementation/` (`assignment_tracking.py` and `bug_comments.py`), with both **statement** and **branch** coverage switched on (`--branch`).

## 2. Overall Coverage (all 60 tests)

Command (from the repository root):

```bash
python -m coverage run --branch --source=sprint3.kalyan.implementation -m unittest sprint3.kalyan.tests.test_sprint3 sprint3.kalyan.tests.test_random_sprint3 sprint3.kalyan.tests.test_white_box_sprint3 sprint3.kalyan.tests.test_concolic_sprint3
python -m coverage report -m
```

| File | Statements | Missed | Branches | Partial | Coverage |
|---|---:|---:|---:|---:|---:|
| `assignment_tracking.py` | 21 | 0 | 12 | 0 | 100% |
| `bug_comments.py` | 24 | 0 | 12 | 0 | 100% |
| **Total** | **45** | **0** | **24** | **0** | **100%** |

## 3. Coverage by Testing Technique

| Technique | Statements | Branches | Coverage.py total | Not reached |
|---|---:|---:|---:|---|
| Black-box, specification-based | 45/45 (100%) | 24/24 (100%) | 100% | – |
| Black-box, random-based | 42/45 (93.3%) | 21/24 (87.5%) | 91% | `bug_comments.py` lines 25, 66, 69 |
| White-box | 45/45 (100%) | 24/24 (100%) | 100% | – |
| Concolic (16 generated inputs replayed) | 45/45 (100%) | 24/24 (100%) | 100% | – |
| **All tests combined** | **45/45 (100%)** | **24/24 (100%)** | **100%** | – |

**Random-based gaps:** line 25 ("not an object" in `add_bug_comment`) is not reached because the UR29 random test always sends an object; lines 66 and 69 (403 and 404 in `list_bug_comments`) are not reached because the UR30 random test checks comment sequences only. All three are covered by the specification-based and white-box tests.

**Concolic measurement:** the concolic explorer records paths with `sys.settrace`, which Coverage.py also uses, so coverage cannot be measured during the exploration itself. The 16 inputs it generates are replayed without the recorder and measured instead:

```bash
python -m coverage run --branch --source=sprint3.kalyan.implementation -m sprint3.kalyan.tests.concolic_sprint3 --replay
python -m coverage report -m
```

## 4. Interpretation

- Every statement and every branch of the four Sprint 3 functions is executed by the test suite.
- 100% branch coverage means each `if` was observed both true and false. Together with the path tests in `WHITE_BOX_TESTING.md`, all 16 independent paths are executed.
- Coverage shows which code ran; the pass results in `SPRINT3_TEST_RESULTS.md` show that the code behaved as specified on those runs.

## 5. Evidence

- `COVERAGE_BY_TECHNIQUE.txt`: recorded command and Coverage.py report for each technique
- `SPRINT3_PYTHON_TEST_RUN.txt`: full verbose test run followed by the overall coverage report
