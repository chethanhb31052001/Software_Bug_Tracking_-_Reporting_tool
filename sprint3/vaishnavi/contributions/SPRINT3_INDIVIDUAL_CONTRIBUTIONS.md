# Sprint 3 – Individual Contributions

**Contributor:** Vaishnavi Morsu

**Module:** CO7095 – Software Measurement and QA

**Project:** Software Bug Tracking and Reporting Tool

**Sprint:** Sprint 3

**Assigned Issue:** #58

---

## 1. Assigned User Stories

| Requirement | User Story | Story Points |
|---|---|---:|
| UR36 | Require Authentication for Protected Actions | 4 |
| UR38 | Validate API Input | 3 |
| UR39 | Keep Project Records Separate | 4 |
| **Total** | **3 User Stories** | **11** |

---

## 2. Individual Implementation Contributions

### UR36 – Require Authentication for Protected Actions

**Story Points:** 4

**Objective:**

Ensure that protected operations require valid authentication.

**Implementation Contributions:**

- Implemented access token validation.
- Used SHA-256 hashing for access tokens.
- Stored authentication details using SQLite.
- Implemented token expiration validation.
- Rejected missing authentication tokens.
- Rejected invalid authentication tokens.
- Rejected expired authentication tokens.
- Implemented appropriate authentication response codes.

**Testing Results:**

- Total tests: 4
- Passed: 4
- Failed: 0
- Pass rate: 100%

**Implementation Evidence:**

- [UR36 Implementation Documentation](../implementation/UR36_Implementation.md)
- [UR36 Python Implementation](../implementation/UR36_Implementation.py)

---

### UR38 – Validate API Input

**Story Points:** 3

**Objective:**

Ensure that invalid input is rejected before processing bug records.

**Implementation Contributions:**

- Implemented input object validation.
- Implemented required field validation.
- Implemented data type validation.
- Rejected missing and empty required values.
- Implemented severity validation.
- Implemented priority validation.
- Implemented environment field validation.
- Returned appropriate validation response codes.

**Testing Results:**

- Total tests: 7
- Passed: 7
- Failed: 0
- Pass rate: 100%

**Implementation Evidence:**

- [UR38 Implementation Documentation](../implementation/UR38_Implementation.md)
- [UR38 Python Implementation](../implementation/UR38_Implementation.py)

---

### UR39 – Keep Project Records Separate

**Story Points:** 4

**Objective:**

Ensure that bug reports and comments remain associated with their correct projects.

**Implementation Contributions:**

- Implemented project-specific bug retrieval.
- Implemented project and bug identifier validation.
- Used parameterised SQL queries.
- Implemented SQLite foreign key relationships.
- Prevented cross-project bug retrieval.
- Prevented cross-project bug modification.
- Implemented bug-specific comment storage.
- Prevented cross-project comment retrieval.
- Verified that unrelated project records remain unchanged.

**Testing Results:**

- Total tests: 9
- Passed: 9
- Failed: 0
- Pass rate: 100%

**Implementation Evidence:**

- [UR39 Implementation Documentation](../implementation/UR39_Implementation.md)
- [UR39 Python Implementation](../implementation/UR39_Implementation.py)

---

## 3. Individual Testing Contributions

**Testing Framework:** Python unittest

**Programming Language:** Python

**Database:** SQLite

**Development Environment:** Visual Studio Code

**Test Execution Date:** 13 December 2026

### Testing Activities

- Positive testing.
- Negative testing.
- Authentication testing.
- Input validation testing.
- Project data isolation testing.
- Automated unit testing.
- Database integrity verification.
- Test result documentation.

### Individual Test Execution Summary

| User Story | Tests Executed | Passed | Failed | Pass Rate |
|---|---:|---:|---:|---:|
| UR36 | 4 | 4 | 0 | 100% |
| UR38 | 7 | 7 | 0 | 100% |
| UR39 | 9 | 9 | 0 | 100% |
| **Total** | **20** | **20** | **0** | **100%** |

### Overall Test Results

- **Total Tests Executed:** 20
- **Tests Passed:** 20
- **Tests Failed:** 0
- **Errors:** 0
- **Execution Time:** 0.002 seconds
- **Success Rate:** 100%
- **Individual Unit Test Status:** PASSED

### Test Execution Command

```bash
python -m unittest test_sprint3 -v
```

### Test Execution Output

```text
----------------------------------------------------------------------
Ran 20 tests in 0.002s

OK
```

All 20 automated unit tests passed successfully against the individual standalone implementation modules.

**Testing Evidence:**

- [Sprint 3 Individual Test Cases](../tests/SPRINT3_TEST_CASES.md)
- [Sprint 3 Python Test Script](../tests/test_sprint3.py)
- [Sprint 3 Test Execution Results](../results/SPRINT3_TEST_RESULTS.md)
- [Python Test Execution Output](../results/SPRINT3_PYTHON_TEST_RUN.txt)

---

## 4. Documentation Contributions

The individual Sprint 3 documentation covers:

- Individual user story descriptions.
- User story acceptance criteria.
- Individual implementation documentation.
- Python implementation evidence.
- Individual test case documentation.
- Automated unit test scripts.
- Test execution results.
- Individual contribution and reflection documentation.

**Supporting Evidence:**

- [Sprint 3 Individual User Stories](../user_stories/SPRINT3_USER_STORIES.md)

---

## 5. Team Collaboration

My assigned Sprint 3 user stories focus on improving the security, reliability and data integrity of the Software Bug Tracking and Reporting Tool.

UR36 supports secure authentication by validating access tokens and rejecting unauthenticated requests.

UR38 supports reliable data processing by identifying and rejecting invalid input values.

UR39 supports database integrity by maintaining correct relationships between projects, bug reports and comments.

These requirements complement the functionality developed by other team members during Sprint 1 and Sprint 2.

The individual implementation modules provide evidence of the assigned functionality. Integration with the shared Flask application requires separate verification.

---

## 6. Individual Reflection

During Sprint 3, I developed individual implementation modules for authentication, API input validation and project data isolation.

This work helped me improve my understanding of secure software development, database relationships and automated software testing.

I learned how authentication tokens can be validated, how incorrect input can be rejected and how database queries can prevent records from being accessed or modified using incorrect project identifiers.

Automated unit testing helped me verify the expected behaviour of the three individual implementation modules.

All 20 individual unit tests passed successfully, demonstrating the expected behaviour of the tested scenarios.

### Skills Developed

- Python programming.
- Secure software development.
- Authentication and authorisation concepts.
- Access token management.
- Input validation.
- SQLite database management.
- Parameterised SQL queries.
- Project data isolation.
- Automated unit testing.
- Software quality assurance.
- GitHub version control.
- Agile Scrum methodology.

### Limitations and Future Improvements

The individual tests use standalone Python modules and an in-memory SQLite database.

Further integration testing is required to verify the same functionality within the complete Flask application, including protected API endpoints and project membership permissions.

Additional validation tests can also improve coverage of unsupported fields and malformed HTTP requests.

---

## 7. Overall Individual Contribution Summary

| Contribution | Status |
|---|---|
| UR36 Standalone Implementation | Completed |
| UR38 Standalone Implementation | Completed |
| UR39 Standalone Implementation | Completed |
| Individual Automated Unit Testing | Passed |
| Individual Test Execution | 20/20 Passed |
| Individual Contribution Documentation | Prepared |
| Integrated Flask Application Verification | Pending |
| Pull Request and Final Issue Closure | Pending |

---

## 8. Conclusion

My Sprint 3 individual contribution covers three assigned user stories representing 11 agreed story points.

The individual implementation work focuses on authentication, input validation and project data isolation.

A total of 20 automated unit tests were executed, with all 20 tests passing successfully and no failures or errors.

The individual implementation modules demonstrate functionality that supports the security, reliability and data integrity of the Software Bug Tracking and Reporting Tool.

Final integrated application verification and pull request approval are required before closing the assigned Sprint 3 issue.

