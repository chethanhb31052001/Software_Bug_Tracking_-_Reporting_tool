# Sprint 3 – Individual Test Execution Results

**Contributor:** Vaishnavi Morsu

**Module:** CO7095 – Software Measurement and QA

**Project:** Software Bug Tracking and Reporting Tool

**Sprint:** Sprint 3

**Assigned Issue:** #58

**Test Execution Date:** 13 December 2026

---

## 1. Testing Overview

This document presents the individual automated test
execution results for the three user stories assigned
to Vaishnavi Morsu during Sprint 3.

The testing focuses on authentication, API input
validation and project data isolation.

## 2. Testing Environment

- Programming Language: Python 3.13
- Testing Framework: Python unittest
- Database: SQLite
- Development Environment: Visual Studio Code
- Operating System: Windows
- Terminal: PowerShell
- Database Type: In-memory SQLite database

## 3. Assigned User Stories

| Requirement | Description | Story Points |
|---|---|---:|
| UR36 | Require Authentication for Protected Actions | 4 |
| UR38 | Validate API Input | 3 |
| UR39 | Keep Project Records Separate | 4 |
| **Total** | **3 User Stories** | **11** |

---

## 4. UR36 – Authentication Test Results

| Test ID | Test Scenario | Expected | Actual | Result |
|---|---|---:|---:|---|
| UR36-TC01 | Valid access token | 200 | 200 | PASS |
| UR36-TC02 | Missing access token | 401 | 401 | PASS |
| UR36-TC03 | Invalid access token | 401 | 401 | PASS |
| UR36-TC04 | Expired access token | 401 | 401 | PASS |

### UR36 Execution Summary

- Total tests executed: 4
- Tests passed: 4
- Tests failed: 0
- Errors: 0
- Success rate: 100%
- Status: PASSED

### Evaluation

The authentication module successfully accepted valid
access tokens and rejected missing, invalid and
expired tokens in the tested scenarios.

**Supporting Evidence:**

- [UR36 Implementation Documentation](../implementation/UR36_Implementation.md)
- [UR36 Python Implementation](../implementation/UR36_Implementation.py)

---

## 5. UR38 – API Input Validation Test Results

| Test ID | Test Scenario | Expected | Actual | Result |
|---|---|---:|---:|---|
| UR38-TC01 | Valid input | 200 | 200 | PASS |
| UR38-TC02 | Invalid JSON object | 400 | 400 | PASS |
| UR38-TC03 | Missing title | 400 | 400 | PASS |
| UR38-TC04 | Invalid data type | 400 | 400 | PASS |
| UR38-TC05 | Invalid severity | 400 | 400 | PASS |
| UR38-TC06 | Invalid priority | 400 | 400 | PASS |
| UR38-TC07 | Invalid environment | 400 | 400 | PASS |

### UR38 Execution Summary

- Total tests executed: 7
- Tests passed: 7
- Tests failed: 0
- Errors: 0
- Success rate: 100%
- Status: PASSED

### Evaluation

The input validation module successfully accepted
valid bug report data and rejected invalid input
objects, missing fields, incorrect data types and
unsupported severity and priority values.

**Supporting Evidence:**

- [UR38 Implementation Documentation](../implementation/UR38_implementation.md)
- [UR38 Python Implementation](../implementation/UR38_Implementation.py)

---

## 6. UR39 – Project Data Isolation Test Results

| Test ID | Test Scenario | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| UR39-TC01 | Retrieve Project A bugs | Project A records only | Project A records only | PASS |
| UR39-TC02 | Retrieve Project B bugs | Project B records only | Project B records only | PASS |
| UR39-TC03 | Correct project access | 200 | 200 | PASS |
| UR39-TC04 | Cross-project access | 404 | 404 | PASS |
| UR39-TC05 | Cross-project update | 404 | 404 | PASS |
| UR39-TC06 | Add comment | 201 | 201 | PASS |
| UR39-TC07 | Correct project comments | 200 | 200 | PASS |
| UR39-TC08 | Cross-project comments | 404 | 404 | PASS |
| UR39-TC09 | Project B remains unchanged | Original records retained | Original records retained | PASS |

### UR39 Execution Summary

- Total tests executed: 9
- Tests passed: 9
- Tests failed: 0
- Errors: 0
- Success rate: 100%
- Status: PASSED

### Evaluation

The project data isolation module successfully
retrieved project-specific bug records and rejected
requests using incorrect project and bug combinations.

The tests also verified that comments remained
associated with their correct bug reports and that
unrelated project records remained unchanged.

**Supporting Evidence:**

- [UR39 Implementation Documentation](../implementation/UR39_implementation.md)
- [UR39 Python Implementation](../implementation/UR39_Implementation.py)

---

## 7. Overall Individual Test Execution Summary

| User Story | Tests Executed | Passed | Failed | Errors | Pass Rate |
|---|---:|---:|---:|---:|---:|
| UR36 | 4 | 4 | 0 | 0 | 100% |
| UR38 | 7 | 7 | 0 | 0 | 100% |
| UR39 | 9 | 9 | 0 | 0 | 100% |
| **Total** | **20** | **20** | **0** | **0** | **100%** |

### Final Execution Results

- Total tests executed: 20
- Total tests passed: 20
- Total tests failed: 0
- Total errors: 0
- Execution time: 0.002 seconds
- Overall success rate: 100%
- Individual unit test status: PASSED

---

## 8. Python Test Execution Command

The individual automated tests were executed using
the following command in the local Sprint 3 folder:

```bash
python -m unittest test_sprint3 -v
```

### Actual Terminal Summary

```text
----------------------------------------------------------------------
Ran 20 tests in 0.002s

OK
```

The automated test suite completed successfully
without any reported failures or errors.

---

## 9. Testing Techniques

The individual testing activities included:

- Positive testing
- Negative testing
- Authentication testing
- Input validation testing
- Equivalence partitioning
- Database integrity testing
- Project data isolation testing
- Automated unit testing

---

## 10. Defect Tracking

No failures or errors were reported during the
execution of the 20 individual automated tests.

| Requirement | Tests Failed | Defects Identified During Execution |
|---|---:|---:|
| UR36 | 0 | 0 |
| UR38 | 0 | 0 |
| UR39 | 0 | 0 |
| **Total** | **0** | **0** |

This does not establish that the complete application
is free from defects.

---

## 11. Supporting Evidence

### Implementation Evidence

- [UR36 Python Implementation](../implementation/UR36_Implementation.py)
- [UR38 Python Implementation](../implementation/UR38_Implementation.py)
- [UR39 Python Implementation](../implementation/UR39_Implementation.py)

### Testing Evidence

- [Individual Test Cases](../tests/SPRINT3_TEST_CASES.md)
- [Python Automated Test Script](../tests/test_sprint3.py)
- [Python Test Execution Output](SPRINT3_PYTHON_TEST_RUN.txt)

### Additional Documentation

- [Individual Contributions](../contributions/SPRINT3_INDIVIDUAL_CONTRIBUTIONS.md)
- [Individual User Stories](../user_stories/SPRINT3_USER_STORIES.md)

---

## 12. Testing Limitations

The automated tests were executed against individual
standalone Python implementation modules using an
in-memory SQLite database.

The results demonstrate the expected behaviour of
the tested individual functionality.

Further integration testing is required to verify
authentication, HTTP request validation and project
membership permissions within the complete Flask
application.

---

## 13. Conclusion

All 20 individual automated unit tests for UR36,
UR38 and UR39 were executed successfully.

The test suite achieved a 100% pass rate with zero
failures and zero errors in 0.002 seconds.

The results demonstrate the expected authentication,
input validation and project data isolation behaviour
of the individual implementation modules.

Final integrated application verification remains
necessary before closing the assigned Sprint 3 issue.

