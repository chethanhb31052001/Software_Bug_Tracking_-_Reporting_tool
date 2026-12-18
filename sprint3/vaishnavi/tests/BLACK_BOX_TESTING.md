# Sprint 3 – Black-Box Testing

**Contributor:** Vaishnavi Morsu

**Module:** CO7095 – Software Measurement and QA

**Project:** Software Bug Tracking and Reporting Tool

**Sprint:** Sprint 3

**Assigned Issue:** #59

**Assigned User Stories:** UR36, UR38, UR39

---

## 1. Introduction

Black-box testing is a software testing technique
that evaluates system functionality by examining
inputs and outputs without considering the internal
implementation structure.

The objective of this testing is to verify
authentication, API input validation and project
data isolation against their specified requirements.

## 2. Testing Objectives

- Verify that valid inputs produce expected results.
- Ensure invalid inputs are rejected appropriately.
- Verify authentication requirements.
- Identify unexpected application behaviour.
- Ensure project records remain separate.
- Improve software reliability and security.

## 3. Black-Box Specification-Based Testing

Specification-based testing derives test cases from
documented user requirements and acceptance criteria.

The following scenarios were tested using individual
Python implementation modules.

### 3.1 UR36 – Require Authentication for Protected Actions

| Test ID | Input | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| UR36-TC01 | Valid token | 200 | 200 | PASS |
| UR36-TC02 | Missing token | 401 | 401 | PASS |
| UR36-TC03 | Invalid token | 401 | 401 | PASS |
| UR36-TC04 | Expired token | 401 | 401 | PASS |

**Testing Technique:** Equivalence Partitioning

**Result:** All four individual test cases passed.

### 3.2 UR38 – Validate API Input

| Test ID | Input | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| UR38-TC01 | Valid bug details | 200 | 200 | PASS |
| UR38-TC02 | Invalid input object | 400 | 400 | PASS |
| UR38-TC03 | Missing title | 400 | 400 | PASS |
| UR38-TC04 | Incorrect data type | 400 | 400 | PASS |
| UR38-TC05 | Invalid severity | 400 | 400 | PASS |
| UR38-TC06 | Invalid priority | 400 | 400 | PASS |
| UR38-TC07 | Invalid environment | 400 | 400 | PASS |

**Testing Technique:** Equivalence Partitioning

**Result:** All seven individual test cases passed.

### 3.3 UR39 – Keep Project Records Separate

| Test ID | Test Scenario | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| UR39-TC01 | Retrieve Project A bugs | Project A records only | Correct records | PASS |
| UR39-TC02 | Retrieve Project B bugs | Project B records only | Correct records | PASS |
| UR39-TC03 | Correct project access | 200 | 200 | PASS |
| UR39-TC04 | Cross-project access | 404 | 404 | PASS |
| UR39-TC05 | Cross-project update | 404 | 404 | PASS |
| UR39-TC06 | Add valid comment | 201 | 201 | PASS |
| UR39-TC07 | Retrieve correct project comments | 200 | 200 | PASS |
| UR39-TC08 | Cross-project comments | 404 | 404 | PASS |
| UR39-TC09 | Verify unrelated project records | Unchanged | Unchanged | PASS |

**Testing Technique:** Positive and Negative Testing

**Result:** All nine individual test cases passed.

---

## 4. Equivalence Partitioning

Equivalence partitioning divides input data into
groups that are expected to produce similar results.

| User Story | Valid Partition | Invalid Partition |
|---|---|---|
| UR36 | Valid and active token | Missing, invalid or expired token |
| UR38 | Correct field types and supported values | Missing fields, incorrect types and unsupported values |
| UR39 | Matching project and bug identifiers | Mismatched project and bug identifiers |

This technique reduces unnecessary duplication
while testing representative input categories.

---

## 5. Boundary Value Analysis

Boundary value analysis examines inputs at or near
the limits of accepted values.

The following additional boundary tests are proposed.

| Test ID | User Story | Boundary Input | Expected Result | Status |
|---|---|---|---|---|
| BVA01 | UR36 | Token immediately before expiration | Accepted | Pending |
| BVA02 | UR36 | Token after expiration | Rejected | Pending |
| BVA03 | UR38 | Empty title | 400 | Pending |
| BVA04 | UR38 | One-character title with other valid fields | 200 | Pending |
| BVA05 | UR38 | Whitespace-only title | 400 | Pending |

These additional cases require separate execution
before their results can be confirmed.

---

## 6. Black-Box Random-Based Testing

Random-based testing uses randomly generated input
values to evaluate software behaviour beyond
predefined test cases.

Python's random module can be used with a fixed
seed to make test execution reproducible.

### 6.1 UR36 – Random Authentication Testing

Proposed test inputs:

- Random unregistered access tokens.
- Random token lengths.
- Random alphanumeric token values.

Expected behaviour:

- Unregistered tokens are rejected.
- Authentication returns status 401.
- The function handles inputs without crashing.

### 6.2 UR38 – Random Input Validation Testing

Proposed test inputs:

- Random valid bug titles.
- Random unsupported severity values.
- Random unsupported priority values.
- Random numeric values for text fields.

Expected behaviour:

- Valid input is accepted.
- Invalid input returns status 400.
- Validation errors are handled appropriately.

### 6.3 UR39 – Random Project Isolation Testing

Proposed test inputs:

- Random nonexistent project identifiers.
- Random nonexistent bug identifiers.
- Random combinations of mismatched project
  and bug identifiers.

Expected behaviour:

- Incorrect project and bug combinations are rejected.
- Unrelated project records are not modified.
- Records remain associated with the correct project.

### 6.4 Random-Based Testing Plan

| User Story | Planned Random Cases | Execution Status |
|---|---:|---|
| UR36 | 10 | Pending |
| UR38 | 10 | Pending |
| UR39 | 10 | Pending |
| **Total** | **30** | **Pending** |

Random seed: 42

The random-based test results will be recorded
after executing the additional automated test script.

---

## 7. Specification-Based Test Results

| User Story | Executed | Passed | Failed | Errors |
|---|---:|---:|---:|---:|
| UR36 | 4 | 4 | 0 | 0 |
| UR38 | 7 | 7 | 0 | 0 |
| UR39 | 9 | 9 | 0 | 0 |
| **Total** | **20** | **20** | **0** | **0** |

**Testing Framework:** Python unittest

**Test Execution Date:** 13 December 2026

**Recorded Execution Time:** 0.002 seconds

**Pass Rate:** 100%

**Individual Unit Testing Status:** PASSED

---

## 8. Supporting Evidence

### Implementation Evidence

- [UR36 Python Implementation](../implementation/UR36_Implementation.py)
- [UR38 Python Implementation](../implementation/UR38_Implementation.py)
- [UR39 Python Implementation](../implementation/UR39_Implementation.py)

### Testing Evidence

- [Individual Test Cases](SPRINT3_TEST_CASES.md)
- [Python Automated Test Script](test_sprint3.py)
- [Python Test Execution Output](../results/SPRINT3_PYTHON_TEST_RUN.txt)
- [Test Execution Results](../results/SPRINT3_TEST_RESULTS.md)

### Related Issues

- [S3-08: Implement Assigned User Stories](https://github.com/chethanhb31052001/Software_Bug_Tracking_-_Reporting_tool/issues/58)
- [S3-09: Test Assigned User Stories](https://github.com/chethanhb31052001/Software_Bug_Tracking_-_Reporting_tool/issues/59)

---

## 9. Testing Limitations

The existing tests were executed against standalone
Python implementation modules.

The results do not establish complete Flask API
integration, HTTP endpoint behaviour or full
application security.

Random-based testing, additional boundary testing
and code coverage measurement remain pending.

---

## 10. Conclusion

Specification-based black-box testing was applied
to the individual functionality of UR36, UR38
and UR39.

All 20 existing automated unit tests passed
successfully without failures or errors.

The results demonstrate the expected behaviour
of authentication, input validation and project
data isolation in the tested modules.

Additional random-based and integrated application
testing will provide further verification.

