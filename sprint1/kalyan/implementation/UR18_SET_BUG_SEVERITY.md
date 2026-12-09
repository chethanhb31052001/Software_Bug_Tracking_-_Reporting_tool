# UR18 – Set Bug Severity

**Module:** CO7095 Software Measurement and QA
**Contributor:** Kalyan
**Sprint:** Sprint 1 (2–23 November 2026)

## 1. User Story

As a Reporter, I want to select a severity so that the impact of a bug is recorded.

## 2. Acceptance Criteria

- Only the supported severities `low`, `medium`, `high` and `critical` are accepted.
- The severity defaults to `medium` when none is supplied.
- Unsupported severity values are rejected when submitting and when editing a bug.

## 3. Implementation Details

**Implementation file:** `sprint1/kalyan/implementation/bug_reporting.py`

**Main function:** `validate_severity(severity)`

Severity is validated by `validate_severity()` in `bug_reporting.py`, which accepts only `low`, `medium`, `high` and `critical`. The same function is used by:

- `create_bug()` when a bug is submitted (default `medium` when no severity is given).
- `edit_bug()` in `bug_editing.py` when a bug is edited.

The comparison is exact, so values such as `HIGH`, an empty value or a number are rejected with status 400.

## 4. Shared Application Integration

The shared Flask application validates severity in `POST /projects/<project_id>/bugs` and `PATCH /projects/<project_id>/bugs/<bug_id>` using the same four values.

## 5. Individual Test Cases

The following tests are implemented in `sprint1/kalyan/tests/test_sprint1.py`:

| Test method | Purpose |
|---|---|
| `test_every_supported_severity_is_accepted` | Submit one bug for each of `low`, `medium`, `high`, `critical`. |
| `test_severity_defaults_to_medium` | Submit a bug without a severity. |
| `test_unsupported_severity_is_rejected` | Submit `extreme`, `HIGH`, an empty value and a number. |
| `test_severity_can_be_changed_to_supported_value` | Edit severity to `critical`. |
| `test_severity_cannot_be_changed_to_unsupported_value` | Edit severity to `blocker`. |

### 5.1 Test Results

All 5 individual UR18 tests passed during execution on 9 December 2026.

| Result | Count |
|---|---:|
| Tests executed | 5 |
| Passed | 5 |
| Failed | 0 |
| Errors | 0 |

**Overall result:** PASS

## 6. Conclusion

UR18 restricts severity to the four supported values when bugs are submitted and edited, with `medium` as the default. All 5 individual UR18 tests passed.
