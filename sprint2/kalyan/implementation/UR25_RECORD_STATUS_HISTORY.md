# UR25 – Record Status History

**Module:** CO7095 Software Measurement and QA
**Contributor:** Kalyan
**Sprint:** Sprint 2 (24 November – 14 December 2026)

## 1. User Story

As a Project Manager, I want status changes recorded so that the bug's progress can be reviewed.

## 2. Acceptance Criteria

- A genuine status change records the old status, new status and the user who made the change.
- Submitting the same status does not add a duplicate history entry.
- Every change is kept in the order it happened.

## 3. Implementation Details

**Implementation file:** `sprint2/kalyan/implementation/bug_workflow.py`

**Main function:** `update_bug_status(...)` and `get_status_history(connection, bug_id)`

`update_bug_status()` reads the bug's current status before updating it. If the new status is different, it inserts a row into `bug_status_history` with the bug ID, the user who made the change, the old status and the new status. If the status is the same, no history row is added, and the response shows `history_recorded: false`.

`get_status_history(connection, bug_id)` returns all history rows for a bug in the order they were recorded.

## 4. Shared Application Integration

The shared Flask application records history in the same `bug_status_history` table and also skips the insert when the status is unchanged.

## 5. Individual Test Cases

The following tests are implemented in `sprint2/kalyan/tests/test_sprint2.py`:

| Test method | Purpose |
|---|---|
| `test_status_change_is_recorded_in_history` | Change status once and read the history. |
| `test_same_status_does_not_add_history` | Send the same status twice. |
| `test_history_keeps_every_change_in_order` | Change status three times. |

### 5.1 Test Results

All 3 individual UR25 tests passed during execution on 9 December 2026.

| Result | Count |
|---|---:|
| Tests executed | 3 |
| Passed | 3 |
| Failed | 0 |
| Errors | 0 |

**Overall result:** PASS

## 6. Conclusion

UR25 records each genuine status change with the old status, new status and user, without duplicate entries. All 3 individual UR25 tests passed.
