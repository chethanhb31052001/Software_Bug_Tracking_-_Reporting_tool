
# Sprint 2 — Test Execution Results

**Contributor:** Chethan  
**Sprint:** Sprint 2  
**Execution date:** 4 December 2026

## Test Execution

**Test framework:** Python `unittest`

**Command executed:**

```powershell
python -m unittest test_main -v
```

## Results

- Total tests executed: 50
- Passed: 50
- Failed: 0
- Errors: 0
- Execution time: 8.062 seconds
- Overall result: PASS

## Relevant Sprint 2 Evidence

### UR06 — Password Security

- `test_password_is_stored_as_hash_not_plain_text` — Passed.

### UR09 — List My Projects

- `test_member_can_view_project_and_project_list` — Passed.
- The test verifies that two users see their own projects and not each other's projects.

### UR10 — Update a Project

- `test_creator_can_update_project_name_and_description` — Passed.
- `test_project_update_rejects_duplicate_name` — Passed.
- `test_project_update_validation_cases` — Passed.

## Evidence Limitation

The reported results represent the complete shared project test suite, not 50 tests written exclusively for my assigned requirements.

## Attribution Note

The test results demonstrate successful execution of the shared project test suite. They do not independently establish individual authorship of the implementation or tests.
