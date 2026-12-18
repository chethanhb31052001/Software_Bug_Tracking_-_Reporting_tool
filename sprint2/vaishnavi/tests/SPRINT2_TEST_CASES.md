# Sprint 2 – Individual Test Cases

**Module:** CO7095 Software Measurement and QA

**Contributor:** Vaishnavi Morsu

**Sprint:** Sprint 2 (24 November – 14 December 2026)

**Evidence inspection date:** 9 December 2026

**Test framework:** Python `unittest`

## 1. Introduction

This document describes the relevant test cases for my three assigned Sprint 2 user stories:

- UR17 – Include Bug Environment Details.
- UR33 – Filter Bugs by Severity and Priority.
- UR35 – Export Bugs to CSV.

The relevant tests are identified from the shared project `test_main.py` and use Python's `unittest` framework.

## 2. UR17 – Include Bug Environment Details

**Implementation evidence:** `sprint2/vaishnavi/implementation/UR17_Implementation.md`

**Implementation functions:** `create_bug()`, `edit_bug()` and `get_bug()`.

| Test ID | Test method | Test objective | Expected result |
| --- | --- | --- | --- |
| UR17-TC01 | `test_member_can_view_and_edit_bug_details` | Verify that environment information can be updated and retrieved. | Status code 200 and the correct updated environment information are returned. |

## 3. UR33 – Filter Bugs by Severity and Priority

**Implementation evidence:** `sprint2/vaishnavi/implementation/UR33_Implementation.md`

**Implementation function:** `search_project_bugs()`.

| Test ID | Test method | Test objective | Expected result |
| --- | --- | --- | --- |
| UR33-TC01 | `test_search_filters_and_profile_validation` | Verify filtering using valid severity and priority values. | Status code 200 and matching bug records are returned. |
| UR33-TC02 | `test_bug_search_rejects_invalid_severity` | Verify that an unsupported severity filter is rejected. | Status code 400 is returned. |

## 4. UR35 – Export Bugs to CSV

**Implementation evidence:** `sprint2/vaishnavi/implementation/UR35_Implementation.md`

**Implementation function:** `export_project_bugs()`.

| Test ID | Test method | Test objective | Expected result |
| --- | --- | --- | --- |
| UR35-TC01 | `test_member_can_export_bugs_as_csv` | Verify that project bug records can be exported as a CSV file. | Status code 200, CSV content type and the expected bug record are returned. |
| UR35-TC02 | `test_empty_project_csv_contains_headers` | Verify CSV export for a project without bug records. | Status code 200 and CSV column headings are returned. |

## 5. Test Execution Summary

The selected test methods can be executed using:

    python -m unittest test_main -k test_member_can_view_and_edit_bug_details -k test_search_filters_and_profile_validation -k test_bug_search_rejects_invalid_severity -k test_member_can_export_bugs_as_csv -k test_empty_project_csv_contains_headers -v

| User story | Test cases | Passed | Failed |
| --- | ---: | --- | --- |
| UR17 – Environment Details | 1 | 1 | 0 |
| UR33 – Severity and Priority Filtering | 2 | 2 | 0|
| UR35 – CSV Export | 2 | 2 | 0 |
| **Total** | **5** | **5** | **0** |

**Execution date:** Pending confirmation.

**Overall result:** Pending integrated test execution.

## 6. Test Evidence

The original test implementation is available in:

`test_main.py`

The individual implementation evidence is available in:

`sprint2/vaishnavi/implementation/`

The Sprint 2 results documentation is available in:

`sprint2/vaishnavi/results/`

## 7. Evidence Limitations

The five selected test methods belong to the shared project test suite. Individual test execution results must be confirmed before recording a final PASS result.
