# Sprint 3 – Individual Test Cases

**Contributor:** Vaishnavi Morsu

**Module:** CO7095 – Software Measurement and QA

**Project:** Software Bug Tracking and Reporting Tool

**Sprint:** Sprint 3

**Assigned Issue:** #58

**Test Execution Date:** 13 December 2026

**Testing Framework:** Python unittest

---

## 1. Testing Objective

The objective of individual testing is to verify the
functionality of UR36, UR38 and UR39 through positive
and negative automated unit testing.

## 2. UR36 – Require Authentication for Protected Actions

| Test ID | Test Scenario | Test Input | Expected Result | Actual Result | Status |
|---|---|---|---|---|---|
| UR36-TC01 | Valid token | Valid access token | 200 | 200 | PASS |
| UR36-TC02 | Missing token | None | 401 | 401 | PASS |
| UR36-TC03 | Invalid token | Unknown token | 401 | 401 | PASS |
| UR36-TC04 | Expired token | Expired access token | 401 | 401 | PASS |

### Test Summary

- Tests executed: 4
- Tests passed: 4
- Tests failed: 0
- Success rate: 100%

---

## 3. UR38 – Validate API Input

| Test ID | Test Scenario | Test Input | Expected Result | Actual Result | Status |
|---|---|---|---|---|---|
| UR38-TC01 | Valid input | Valid bug details | 200 | 200 | PASS |
| UR38-TC02 | Invalid JSON object | String instead of dictionary | 400 | 400 | PASS |
| UR38-TC03 | Missing title | Title omitted | 400 | 400 | PASS |
| UR38-TC04 | Invalid data type | Numeric title | 400 | 400 | PASS |
| UR38-TC05 | Invalid severity | Unknown severity | 400 | 400 | PASS |
| UR38-TC06 | Invalid priority | Unknown priority | 400 | 400 | PASS |
| UR38-TC07 | Invalid environment | Numeric environment | 400 | 400 | PASS |

### Test Summary

- Tests executed: 7
- Tests passed: 7
- Tests failed: 0
- Success rate: 100%

---

## 4. UR39 – Keep Project Records Separate

| Test ID | Test Scenario | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| UR39-TC01 | Retrieve Project A bugs | Project A records only | Project A records only | PASS |
| UR39-TC02 | Retrieve Project B bugs | Project B records only | Project B records only | PASS |
| UR39-TC03 | Correct project access | 200 | 200 | PASS |
| UR39-TC04 | Cross-project access | 404 | 404 | PASS |
| UR39-TC05 | Cross-project update | 404 | 404 | PASS |
| UR39-TC06 | Add comment | 201 | 201 | PASS |
| UR39-TC07 | Correct project comments | 200 and expected comment | Expected result returned | PASS |
| UR39-TC08 | Cross-project comments | 404 | 404 | PASS |
| UR39-TC09 | Verify Project B unchanged | Original records retained | Original records retained | PASS |

### Test Summary

- Tests executed: 9
- Tests passed: 9
- Tests failed: 0
- Success rate: 100%

---

## 5. Testing Techniques

- Positive testing
- Negative testing
- Equivalence partitioning
- Authentication testing
- Input validation testing
- Database integrity testing
- Project data isolation testing
- Automated unit testing

## 6. Overall Test Case Summary

| User Story | Total Tests | Passed | Failed | Errors |
|---|---:|---:|---:|---:|
| UR36 | 4 | 4 | 0 | 0 |
| UR38 | 7 | 7 | 0 | 0 |
| UR39 | 9 | 9 | 0 | 0 |
| **Total** | **20** | **20** | **0** | **0** |

**Execution Time:** 0.002 seconds

**Overall Pass Rate:** 100%

**Individual Test Status:** PASSED

---

## 7. Test Execution Command

```bash
python -m unittest test_sprint3 -v
```

## 8. Supporting Evidence

- [UR36 Implementation](../implementation/UR36_Implementation.py)
- [UR38 Implementation](../implementation/UR38_Implementation.py)
- [UR39 Implementation](../implementation/UR39_Implementation.py)
- [Python Automated Test Script](test_sprint3.py)
- [Python Test Execution Output](../results/SPRINT3_PYTHON_TEST_RUN.txt)
- [Test Execution Results](../results/SPRINT3_TEST_RESULTS.md)
- [Individual Contributions](../contributions/SPRINT3_INDIVIDUAL_CONTRIBUTIONS.md)

## 9. Conclusion

All 20 individual automated unit tests passed
successfully without any reported failures or errors.

The results demonstrate the expected behaviour of
authentication, input validation and project data
isolation in the standalone implementation modules.

Integrated Flask application testing remains necessary
to verify the complete application functionality.

