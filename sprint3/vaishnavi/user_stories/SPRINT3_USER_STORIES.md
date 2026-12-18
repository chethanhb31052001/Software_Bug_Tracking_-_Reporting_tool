# Sprint 3 – Individual User Stories

**Contributor:** Vaishnavi Morsu

**Module:** CO7095 – Software Measurement and QA

**Project:** Software Bug Tracking and Reporting Tool

**Sprint:** Sprint 3

**Assigned Issue:** #58

**Total Story Points:** 11

---

## 1. Assigned User Stories

| Requirement | User Story | Story Points |
|---|---|---:|
| UR36 | Require Authentication for Protected Actions | 4 |
| UR38 | Validate API Input | 3 |
| UR39 | Keep Project Records Separate | 4 |
| **Total** | **3 User Stories** | **11** |

---

## 2. UR36 – Require Authentication for Protected Actions

**Assigned To:** Vaishnavi Morsu

**Story Points:** 4

### User Story

As a user, I want protected project and bug operations
to require a valid token so that unauthorised users
cannot access them.

### Objective

Improve application security by ensuring that protected
operations require valid authentication.

### Acceptance Criteria

- Missing authentication tokens are rejected.
- Invalid authentication tokens are rejected.
- Expired authentication tokens are rejected.

### Implementation Summary

- Implemented access token validation.
- Used SHA-256 hashing for token storage.
- Implemented token expiration checking.
- Returned appropriate authentication response codes.
- Demonstrated successful validation of valid tokens.

### Testing Evidence

| Test ID | Test Scenario | Result |
|---|---|---|
| UR36-TC01 | Valid access token | PASS |
| UR36-TC02 | Missing access token | PASS |
| UR36-TC03 | Invalid access token | PASS |
| UR36-TC04 | Expired access token | PASS |

**Tests Executed:** 4

**Tests Passed:** 4

**Tests Failed:** 0

**Pass Rate:** 100%

**Individual Unit Test Status:** PASSED

### Supporting Files

- [UR36 Implementation Documentation](../implementation/UR36_Implementation.md)
- [UR36 Python Implementation](../implementation/UR36_Implementation.py)
- [Individual Test Cases](../tests/SPRINT3_TEST_CASES.md)
- [Test Execution Results](../results/SPRINT3_TEST_RESULTS.md)

---

## 3. UR38 – Validate API Input

**Assigned To:** Vaishnavi Morsu

**Story Points:** 3

### User Story

As a user, I want clear errors for invalid request
data so that I can correct my request.

### Objective

Improve application reliability by validating user
input before processing bug report information.

### Acceptance Criteria

- Malformed JSON returns a suitable client error.
- Incorrect field types return suitable client errors.
- Missing required values return suitable client errors.
- Unsupported enum values return suitable client errors.

### Implementation Summary

- Implemented input object validation.
- Implemented required field validation.
- Implemented title and description validation.
- Implemented data type checking.
- Implemented severity and priority validation.
- Implemented environment field validation.
- Returned appropriate validation error messages.

### Testing Evidence

| Test ID | Test Scenario | Result |
|---|---|---|
| UR38-TC01 | Valid input | PASS |
| UR38-TC02 | Invalid JSON object | PASS |
| UR38-TC03 | Missing title | PASS |
| UR38-TC04 | Invalid data type | PASS |
| UR38-TC05 | Invalid severity | PASS |
| UR38-TC06 | Invalid priority | PASS |
| UR38-TC07 | Invalid environment | PASS |

**Tests Executed:** 7

**Tests Passed:** 7

**Tests Failed:** 0

**Pass Rate:** 100%

**Individual Unit Test Status:** PASSED

### Supporting Files

- [UR38 Implementation Documentation](../implementation/UR38_implementation.md)
- [UR38 Python Implementation](../implementation/UR38_Implementation.py)
- [Individual Test Cases](../tests/SPRINT3_TEST_CASES.md)
- [Test Execution Results](../results/SPRINT3_TEST_RESULTS.md)

---

## 4. UR39 – Keep Project Records Separate

**Assigned To:** Vaishnavi Morsu

**Story Points:** 4

### User Story

As a project member, I want bugs and comments
associated with the correct project and bug so that
records do not appear in the wrong place.

### Objective

Maintain data integrity by ensuring that bug reports
and comments remain associated with their correct
projects and bug identifiers.

### Acceptance Criteria

- Queries use the requested project and bug identifiers.
- Updates use the requested project and bug identifiers.
- Queries do not return another project's records.

### Implementation Summary

- Implemented project-specific bug retrieval.
- Implemented project and bug identifier validation.
- Used SQLite foreign key relationships.
- Used parameterised SQL queries.
- Prevented cross-project bug retrieval.
- Prevented cross-project bug modification.
- Implemented bug-specific comment storage.
- Prevented cross-project comment retrieval.
- Verified that unrelated project records remain unchanged.

### Testing Evidence

| Test ID | Test Scenario | Result |
|---|---|---|
| UR39-TC01 | Retrieve Project A bugs | PASS |
| UR39-TC02 | Retrieve Project B bugs | PASS |
| UR39-TC03 | Correct project access | PASS |
| UR39-TC04 | Cross-project access | PASS |
| UR39-TC05 | Cross-project update | PASS |
| UR39-TC06 | Add comment | PASS |
| UR39-TC07 | Correct project comments | PASS |
| UR39-TC08 | Cross-project comments | PASS |
| UR39-TC09 | Verify Project B remains unchanged | PASS |

**Tests Executed:** 9

**Tests Passed:** 9

**Tests Failed:** 0

**Pass Rate:** 100%

**Individual Unit Test Status:** PASSED

### Supporting Files

- [UR39 Implementation Documentation](../implementation/UR39_implementation.md)
- [UR39 Python Implementation](../implementation/UR39_Implementation.py)
- [Individual Test Cases](../tests/SPRINT3_TEST_CASES.md)
- [Test Execution Results](../results/SPRINT3_TEST_RESULTS.md)

---

## 5. Overall User Story Verification

| User Story | Story Points | Tests Executed | Passed | Failed | Unit Test Status |
|---|---:|---:|---:|---:|---|
| UR36 | 4 | 4 | 4 | 0 | PASSED |
| UR38 | 3 | 7 | 7 | 0 | PASSED |
| UR39 | 4 | 9 | 9 | 0 | PASSED |
| **Total** | **11** | **20** | **20** | **0** | **PASSED** |

### Test Execution Summary

- Total assigned user stories: 3
- Total assigned story points: 11
- Total automated tests executed: 20
- Total tests passed: 20
- Total tests failed: 0
- Total errors: 0
- Execution time: 0.002 seconds
- Overall pass rate: 100%
- Test execution date: 13 December 2026

### Test Execution Command

From the original local Sprint 3 folder:

```bash
python -m unittest test_sprint3 -v
```

### Actual Execution Summary

```text
----------------------------------------------------------------------
Ran 20 tests in 0.002s

OK
```

---

## 6. Supporting Evidence

### Implementation Documentation

- [UR36 Implementation](../implementation/UR36_Implementation.md)
- [UR38 Implementation](../implementation/UR38_implementation.md)
- [UR39 Implementation](../implementation/UR39_implementation.md)

### Python Implementation Files

- [UR36 Python Implementation](../implementation/UR36_Implementation.py)
- [UR38 Python Implementation](../implementation/UR38_Implementation.py)
- [UR39 Python Implementation](../implementation/UR39_Implementation.py)

### Testing Evidence

- [Individual Test Cases](../tests/SPRINT3_TEST_CASES.md)
- [Python Automated Test Script](../tests/test_sprint3.py)
- [Python Test Execution Output](../results/SPRINT3_PYTHON_TEST_RUN.txt)
- [Individual Test Execution Results](../results/SPRINT3_TEST_RESULTS.md)

### Contribution Evidence

- [Sprint 3 Individual Contributions](../contributions/SPRINT3_INDIVIDUAL_CONTRIBUTIONS.md)

### Assigned GitHub Issue

- [S3-08: Implement Assigned User Stories](https://github.com/chethanhb31052001/Software_Bug_Tracking_-_Reporting_tool/issues/58)

---

## 7. Testing Limitations

The individual automated tests were executed against
standalone Python implementation modules.

The results verify the tested authentication, input
validation and project data isolation scenarios.

Further integrated Flask application testing is required
to verify protected HTTP endpoints, malformed JSON
requests and project membership permissions.

---

## 8. Conclusion

The individual Sprint 3 contribution covers UR36,
UR38 and UR39, representing 11 assigned story points.

The standalone implementations focus on improving
application security, reliability and data integrity.

All 20 individual automated unit tests passed
successfully with zero failures and zero errors.

Final integrated application verification and pull
request approval remain necessary before closing
the assigned Sprint 3 issue.

