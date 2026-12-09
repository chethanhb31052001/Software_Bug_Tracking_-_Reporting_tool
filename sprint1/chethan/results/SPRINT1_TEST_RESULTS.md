
# Sprint 1 Test Results - Chethan

**Module:** CO7095 Software Measurement and QA  
**Sprint:** Sprint 1 (2-23 November 2026)
**Sprint 1 evidence completion date:** 4 December 2026  
**Individual test execution date:** 9 December 2026

## 1. Individual Sprint 1 Test Execution

The individual Python implementations and automated tests were executed from the repository root using:

    python -m unittest sprint1.chethan.tests.test_sprint1 -v

Execution result:

| Metric | Result |
|---|---:|
| Total tests executed | 15 |
| Passed | 15 |
| Failed | 0 |
| Errors | 0 |
| Execution time | 0.941 seconds |
| Overall result | PASS |

All 15 individual tests completed successfully with the output `OK`.

## 2. Individual Test Results by User Story

### UR01 - Register an Account

| Test method | Purpose | Result |
|---|---|---|
| `test_valid_registration_creates_account` | Checks successful account registration | PASS |
| `test_registration_rejects_invalid_details` | Checks rejection of invalid registration details | PASS |
| `test_registration_rejects_non_text_fields` | Checks rejection of non-text registration fields | PASS |
| `test_duplicate_email_is_rejected` | Checks duplicate email rejection | PASS |
| `test_email_is_normalised` | Checks email whitespace removal and lowercase conversion | PASS |
| `test_password_is_stored_as_hash` | Checks password hashing and verification | PASS |

**UR01 result: 6 passed, 0 failed.**

### UR04 - View My Profile

| Test method | Purpose | Result |
|---|---|---|
| `test_authenticated_user_can_view_own_profile` | Checks authenticated profile retrieval | PASS |
| `test_unauthenticated_user_cannot_view_profile` | Checks rejection without authentication | PASS |
| `test_invalid_token_cannot_view_profile` | Checks rejection of an invalid token | PASS |
| `test_expired_token_cannot_view_profile` | Checks rejection of an expired token | PASS |

**UR04 result: 4 passed, 0 failed.**

### UR05 - Update My Profile Name

| Test method | Purpose | Result |
|---|---|---|
| `test_authenticated_user_can_update_profile_name` | Checks successful profile name update and persistence | PASS |
| `test_profile_name_is_trimmed` | Checks removal of surrounding whitespace | PASS |
| `test_blank_profile_name_is_rejected` | Checks rejection of a blank name | PASS |
| `test_non_text_profile_name_is_rejected` | Checks rejection of a non-text name | PASS |
| `test_non_json_profile_data_is_rejected` | Checks rejection of profile data that is not a dictionary | PASS |

**UR05 result: 5 passed, 0 failed.**

## 3. Individual Evidence Files

The following files provide the individual Sprint 1 implementation and test evidence:

- `implementation/registration.py`
- `implementation/profile_management.py`
- `tests/test_sprint1.py`
- `results/SPRINT1_PYTHON_TEST_RUN.txt`

## 4. Conclusion

The individual implementations and automated tests for UR01, UR04 and UR05 were executed successfully, with all 15 tests passing.

## 5. Additional Shared Project Test Results

The shared project test suite was executed separately on 4 December 2026 using:

    python -m unittest test_main -v

Execution result:

| Metric | Result |
|---|---:|
| Total tests executed | 50 |
| Passed | 50 |
| Failed | 0 |
| Errors | 0 |
| Execution time | 11.661 seconds |
| Overall result | PASS |

The shared project test suite completed successfully with the output `OK`.

**Scope clarification:** These 50 tests are project-wide tests executed against the shared Flask application. They are separate from the 15 individual tests documented above for UR01, UR04 and UR05.
