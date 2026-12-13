# Sprint 3 – Integration Testing

**Contributor:** Vaishnavi Morsu  
**Module:** CO7095 – Software Measurement and QA  
**Project:** Software Bug Tracking and Reporting Tool  
**Date:** 13 December 2026  
**User Stories:** UR36, UR38, UR39

## 1. Introduction

Integration testing evaluates how different components of the software application work together. The shared application test suite was executed to evaluate the interaction between the Flask backend, SQLite database, authentication mechanisms and API functionality.

## 2. Objectives

- Verify interaction between application components.
- Evaluate authentication and protected operations.
- Examine API input validation.
- Evaluate project-specific data access.
- Identify integration failures.
- Check existing functionality through regression testing.

## 3. Testing Environment

| Component | Technology |
|---|---|
| Programming Language | Python 3.13 |
| Backend Framework | Flask |
| Database | SQLite |
| Testing Framework | Python unittest |
| Development Environment | Visual Studio Code |
| Operating System | Windows |
| Application File | main.py |
| Test File | test_main.py |

## 4. Assigned User Story Scope

| User Story | Functionality |
|---|---|
| UR36 | Require Authentication for Protected Actions |
| UR38 | Validate API Input |
| UR39 | Keep Project Records Separate |

These requirements were the focus of my individual Sprint 3 implementation and testing activities.

## 5. Test Execution

The shared application test suite was executed using:

`python -m unittest test_main -v`

The test suite uses the Flask test client and a temporary database to evaluate application behaviour.

## 6. Actual Integration Test Results

| Measurement | Result |
|---|---:|
| Total Tests Executed | 50 |
| Tests Passed | 50 |
| Tests Failed | 0 |
| Errors | 0 |
| Execution Time | 18.155 seconds |
| Pass Rate | 100% |
| Overall Status | PASS |

## 7. Individual Testing Summary

| Testing Measurement | Result |
|---|---:|
| UR36 Code Coverage | 100% |
| UR38 Code Coverage | 92% |
| UR39 Code Coverage | 94% |
| Overall Individual Code Coverage | 95% |
| Random-Based Tests Executed | 7 |
| Random-Based Tests Passed | 7 |

Individual code coverage and shared application test pass rate are