# UR38 – Validate API Input

**Contributor:** Vaishnavi Morsu

**Module:** CO7095 – Software Measurement and QA

**Sprint:** Sprint 3

**Story Points:** 3

**Assigned Issue:** #58

---

## 1. User Story

As a user, I want clear errors for invalid request data
so that I can correct my input.

## 2. Implementation Objective

Ensure that invalid bug report input is rejected before
further application processing.

## 3. Implementation Details

- Implemented input object validation.
- Implemented required field validation.
- Implemented title and description validation.
- Implemented data type checking.
- Rejected missing and empty required values.
- Implemented severity validation.
- Implemented priority validation.
- Implemented environment field validation.
- Returned appropriate validation response codes.

## 4. Technologies Used

- Python
- Python unittest
- Visual Studio Code
- Input validation techniques

## 5. Source Code Evidence

**Python Implementation:** UR38_Implementation.py

### Input Validation Logic

```python
def validate_bug_input(data):

    if not isinstance(data, dict):
        return 400, "Invalid JSON object"

    title = data.get("title", "")
    description = data.get("description", "")

    if not isinstance(title, str):
        return 400, "Title must be text"

    if not isinstance(description, str):
        return 400, "Description must be text"

    if not title.strip():
        return 400, "Title is required"

    if not description.strip():
        return 400, "Description is required"

    severity = data.get("severity", "medium")
    priority = data.get("priority", "normal")

    valid_severities = [
        "low", "medium", "high", "critical"
    ]

    valid_priorities = [
        "low", "normal", "high", "urgent"
    ]

    if severity not in valid_severities:
        return 400, "Invalid severity"

    if priority not in valid_priorities:
        return 400, "Invalid priority"

    environment = data.get("environment", "")

    if not isinstance(environment, str):
        return 400, "Environment must be text"

    return 200, "Input validation successful"
```

## 6. Test Execution Results

| Test ID | Test Scenario | Expected | Actual | Result |
|---|---|---:|---:|---|
| UR38-TC01 | Valid input | 200 | 200 | PASS |
| UR38-TC02 | Invalid JSON object | 400 | 400 | PASS |
| UR38-TC03 | Missing title | 400 | 400 | PASS |
| UR38-TC04 | Invalid data type | 400 | 400 | PASS |
| UR38-TC05 | Invalid severity | 400 | 400 | PASS |
| UR38-TC06 | Invalid priority | 400 | 400 | PASS |
| UR38-TC07 | Invalid environment | 400 | 400 | PASS |

### Testing Summary

- Total tests executed: 7
- Tests passed: 7
- Tests failed: 0
- Success rate: 100%
- Individual implementation status: PASSED

## 7. Execution Command

```bash
python implementation/UR38_Implementation.py
```

## 8. Execution Output

```text
UR38 - API Input Validation Testing
Valid input: (200, 'Input validation successful')
Invalid JSON: (400, 'Invalid JSON object')
Missing title: (400, 'Title is required')
Invalid data type: (400, 'Title must be text')
Invalid severity: (400, 'Invalid severity')
Invalid priority: (400, 'Invalid priority')
Invalid environment: (400, 'Environment must be text')
```


## 10. Conclusion

The standalone UR38 implementation successfully
demonstrates bug report input validation.

All seven individual automated tests passed successfully.

Further integration testing is required to verify
malformed HTTP requests, unsupported update fields
and validation across all relevant API endpoints.

