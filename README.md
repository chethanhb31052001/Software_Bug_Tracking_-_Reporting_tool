# Software Bug Tracking and Reporting Tool

**CO7095 Group Project 2026â€“27**

**Module:** CO7095 â€“ Software Measurement and Quality Assurance
**Project:** Software Bug Tracking and Reporting Tool
**Academic Year:** 2026â€“2027
**Submission Date:** 4 January 2027

---

## 1. Project Overview

This repository contains the Software Bug Tracking and Reporting Tool developed as a group project for the CO7095 Software Measurement and Quality Assurance module.

The project includes the application implementation, user requirements, sprint-based development evidence, individual contributions, testing activities, integration evidence and software measurement documentation.

The application is implemented using Python, Flask and SQLite. It provides functionality for user registration and authentication, project management, bug reporting, assignment, status management, comments, searching and reporting.

The project was developed across three sprints, with implementation and supporting evidence organised by team member and sprint.

## 2. Team Members and Responsibilities

The project was developed collaboratively by the following four team members.

| Team Member | Sprint 1 User Stories | Sprint 2 User Stories | Sprint 3 User Stories |
|---|---|---|---|
| Chethan H Bharatesh | UR01, UR04, UR05 | UR06, UR09, UR10 | UR13, UR32, UR37 |
| Kalyan Kolapalli | UR14, UR18, UR20, UR21, UR22 | UR23, UR24, UR25, UR26 | UR27, UR28, UR29, UR30 |
| Shashank Musturu Rammohan | UR02, UR08, UR11 | UR15, UR16, UR19 | UR31, UR34, UR40 |
| Vaishnavi | UR03, UR07, UR12 | UR17, UR33, UR35 | UR36, UR38, UR39 |

Additional project responsibilities included:

- **Chethan H Bharatesh:** Implementation, testing, CMMI Level 2 documentation, burndown charts, team velocity evidence, and symbolic and concolic testing.
- **Kalyan Kolapalli:** Implementation, testing, Earned Value Management (EVM), COCOMO II estimation and supporting ZIP package evidence.
- **Shashank Musturu Rammohan:** Implementation, testing, COCOMO I estimation and PERT time calculations.
- **Vaishnavi:** Implementation, testing, Planning Poker, PERT network diagram and critical path analysis.

The repository contains the implementation, tests and supporting evidence associated with the individual contributions.

## 3. Technology Stack and Requirements

### 3.1 Technologies

| Technology | Purpose |
|---|---|
| Python | Application implementation |
| Flask | Web application framework |
| SQLite | Database management |
| unittest | Automated testing |
| Coverage.py | Code coverage measurement |
| Git and GitHub | Version control and collaboration |

### 3.2 Software Requirements

The project requires:

- Python 3.
- pip, the Python package installer.
- A virtual environment.
- Flask, installed through the project's requirements file.
- Coverage.py when executing coverage measurement commands.

The project was tested in a local environment using Python 3.12.10, Flask 3.1.3 and Coverage.py 7.18.0.

## 4. Repository Structure

The repository is organised into shared application files, requirements documentation, sprint-specific contributions, individual tests, team testing evidence and measurement documentation.

Important locations include:

| Directory or File | Purpose |
|---|---|
| `src/bug_tracker/` | Main application implementation |
| `src/bug_tracker/main.py` | Flask application and route definitions |
| `requirements.txt` | Application dependencies |
| `USER_REQUIREMENTS.md` | User requirements UR01â€“UR40 |
| `tests/` | Shared application tests |
| `sprint1/` | Sprint 1 implementation and evidence |
| `sprint2/` | Sprint 2 implementation and evidence |
| `sprint3/` | Sprint 3 implementation and evidence |
| `team_testing/` | Shared testing documentation and results |
| `docs/cmmi_level_2/` | CMMI Level 2 documentation |
| `docs/measurement/` | Software measurement evidence |

Individual sprint contributions are organised under the relevant member directories:

- `sprint1/chethan/`, `sprint1/kalyan/`, `sprint1/shashank/`, `sprint1/vaishnavi/`
- `sprint2/chethan/`, `sprint2/kalyan/`, `sprint2/shashank/`, `sprint2/vaishnavi/`
- `sprint3/chethan/`, `sprint3/kalyan/`, `sprint3/shashank/`, `sprint3/vaishnavi/`

These directories contain implementation files, tests, results and supporting evidence according to each member's contribution.

## 5. Installation and Environment Setup

### 5.1 Clone the Repository

Clone the project repository and navigate to its root directory.

```powershell
git clone <repository-url>
cd Software_Bug_Tracking_-_Reporting_tool
```

### 5.2 Create a Virtual Environment

```powershell
python -m venv .venv
```

### 5.3 Activate the Virtual Environment

For Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 5.4 Install Dependencies

```powershell
python -m pip install -r requirements.txt
```

The current `requirements.txt` declares:

```text
Flask>=3.0,<4.0
```

Coverage.py is an additional testing tool and can be installed separately when required:

```powershell
python -m pip install coverage
```

## 6. Database Initialisation

The application uses SQLite.

The database path is defined in:

```text
src/bug_tracker/main.py
```

The database filename is:

```text
src/bug_tracker/bug_tracker.db
```

The application includes an `initialize_database()` function that creates the required database tables using SQLite `CREATE TABLE IF NOT EXISTS` statements.

When the application is started directly using the command in Section 7, database initialisation is performed before the Flask development server starts.

The SQLite database is generated locally and excluded from Git through the database entries in `.gitignore`.

## 7. Running the Application

From the repository root, with the virtual environment activated, run:

```powershell
python -m src.bug_tracker.main
```

The Flask development server runs at:

```text
http://127.0.0.1:5001
```

The application can then be accessed through a web browser or tested using the automated test suites.

To stop the development server, press:

```text
Ctrl + C
```

## 8. Testing Instructions

The repository contains shared application tests and individual testing suites organised by team member and sprint.

Run test commands from the repository root with the virtual environment activated.

### 8.1 Shared Application Tests

The shared tests are located in:

```text
tests/
```

The directory contains:

- `test_bug.py`
- `test_bug_manager.py`
- `test_defect_fixes.py`
- `test_main.py`
- `test_report_manager.py`

Execute the shared test suite using:

```powershell
python -m unittest discover -s tests -t . -v
```

**Latest locally verified result on 24 December 2026:**

- Tests executed: 57
- Failures: 0
- Errors: 0
- Result: OK

### 8.2 Chethan's Individual Contributions and Testing

Chethan's implementation and testing evidence is organised by sprint under the following directories:

```text
sprint1/chethan/
sprint2/chethan/
sprint3/chethan/
```

**Sprint 1**

Chethan's Sprint 1 implementation covers UR01, UR04 and UR05.

The Sprint 1 test module is:

```text
sprint1/chethan/tests/test_sprint1.py
```

Run the Sprint 1 tests using:

```powershell
python -m unittest sprint1.chethan.tests.test_sprint1
```

Verified result (24 December 2026):

- Tests executed: 15
- Failures: 0
- Errors: 0
- Result: OK

**Sprint 2**

Chethan's Sprint 2 implementation covers UR06, UR09 and UR10.

The Sprint 2 test module is:

```text
sprint2/chethan/tests/test_sprint2.py
```

Run the Sprint 2 tests using:

```powershell
python -m unittest sprint2.chethan.tests.test_sprint2
```

Verified result (24 December 2026):

- Tests executed: 13
- Failures: 0
- Errors: 0
- Result: OK

**Sprint 3**

Chethan's Sprint 3 implementation covers UR13, UR32 and UR37.

The Sprint 3 test directory contains the following test modules:

- `test_sprint3.py`
- `test_sprint3_random.py`
- `test_sprint3_random_ur13.py`
- `test_sprint3_random_ur37.py`
- `test_white_box_ur13.py`
- `test_white_box_ur32.py`
- `test_white_box_ur37.py`

Run all seven Sprint 3 test modules together using:

```powershell
python -m unittest sprint3.chethan.tests.test_sprint3 sprint3.chethan.tests.test_sprint3_random sprint3.chethan.tests.test_sprint3_random_ur13 sprint3.chethan.tests.test_sprint3_random_ur37 sprint3.chethan.tests.test_white_box_ur13 sprint3.chethan.tests.test_white_box_ur32 sprint3.chethan.tests.test_white_box_ur37
```

Verified result (24 December 2026):

- Tests executed: 45
- Failures: 0
- Errors: 0
- Result: OK

**Additional Concolic Testing Evidence**

The following supporting scripts provide concolic testing evidence for Chethan's Sprint 3 requirements:

- `concolic_ur13.py`
- `concolic_ur32.py`
- `concolic_ur37.py`

These scripts are located in:

```text
sprint3/chethan/tests/
```

They are supporting testing scripts and are executed separately from the standard `unittest` command.

**Additional Responsibilities and Evidence**

Chethan contributed to the team's project measurement and quality assurance activities, including:

- CMMI Level 2 process documentation.
- Sprint burndown and team velocity evidence.
- Symbolic and concolic testing evidence.

The relevant team-level documentation is maintained under:

```text
docs/cmmi_level_2/
docs/measurement/
team_testing/
```

**Combined Verified Test Execution Summary**

The following results were obtained from the individual test commands executed locally on 24 December 2026:

| Test suite | Tests passed |
|---|---:|
| Sprint 1 | 15 |
| Sprint 2 | 13 |
| Sprint 3 | 45 |
| **Total test executions** | **73** |

All 73 test executions completed successfully with zero reported failures and zero errors.

### 8.3 Kalyan's Individual Contributions and Testing

Kalyan's individual implementation and testing evidence is organised by sprint under the following directories:

```text
sprint1/kalyan/
sprint2/kalyan/
sprint3/kalyan/
```

**Sprint 1**

Run Kalyan's Sprint 1 test module using:

```powershell
python -m unittest sprint1.kalyan.tests.test_sprint1
```

Verified result:

- Tests executed: 30
- Failures: 0
- Errors: 0
- Result: OK

**Sprint 2**

Run Kalyan's Sprint 2 test module using:

```powershell
python -m unittest sprint2.kalyan.tests.test_sprint2
```

Verified result:

- Tests executed: 23
- Failures: 0
- Errors: 0
- Result: OK

**Sprint 3**

Run all four Sprint 3 test modules together using:

```powershell
python -m unittest sprint3.kalyan.tests.test_sprint3 sprint3.kalyan.tests.test_random_sprint3 sprint3.kalyan.tests.test_white_box_sprint3 sprint3.kalyan.tests.test_concolic_sprint3
```

Verified result:

- Tests executed: 60
- Failures: 0
- Errors: 0
- Result: OK

**Sprint 3 Integration Tests**

The Sprint 1â€“3 integration tests verify the integrated functionality across the sprint implementations.

Run:

```powershell
python -m unittest sprint3.kalyan.integration.test_integration_sprint1_to_3
```

Verified result:

- Tests executed: 7
- Failures: 0
- Errors: 0
- Result: OK

**Shared Application Integration Tests**

The shared application integration tests cover Kalyan's UR27â€“UR30 functionality within the shared Flask application.

Run:

```powershell
python -m unittest sprint3.kalyan.integration.test_shared_app_ur27_ur30
```

Verified result:

- Tests executed: 13
- Failures: 0
- Errors: 0
- Result: OK

**Team Acceptance Testing**

The team acceptance testing evidence and test module are available under:

```text
sprint2/kalyan/team_testing/
```

Run the acceptance test module using:

```powershell
python -m unittest sprint2.kalyan.team_testing.test_team_acceptance
```

Verified result:

- Tests executed: 60
- Failures: 0
- Errors: 0
- Result: OK

**Additional Measurement and Estimation Evidence**

Kalyan contributed to the team's Earned Value Management and COCOMO II estimation activities.

Supporting evidence includes:

```text
sprint2/kalyan/evm/TEAM_EVM_SPRINT1_SPRINT2.md
sprint2/kalyan/evm/EARNED_VALUE_MANAGEMENT.md
sprint3/kalyan/evm/EARNED_VALUE_MANAGEMENT_FINAL.md
sprint3/kalyan/cocomo/COCOMO_II_FINAL_ESTIMATION.md
sprint3/kalyan/cocomo/measure_size.py
sprint3/kalyan/cocomo/SIZE_MEASUREMENT.txt
```

**Combined Verified Test Execution Summary**

The following results were obtained from the individual test commands executed locally on 24 December 2026:

| Test suite | Tests passed |
|---|---:|
| Sprint 1 | 30 |
| Sprint 2 | 23 |
| Sprint 3 | 60 |
| Sprint 1â€“3 integration | 7 |
| Shared application integration | 13 |
| Team acceptance testing | 60 |
| **Total test executions** | **193** |

All 193 test executions completed successfully with zero reported failures and zero errors.

These figures represent the sum of the results from the listed test commands and are not presented as a count of unique test cases. The team acceptance test result is reported separately from Kalyan's individual sprint and integration test results.

**Additional Documentation**

Kalyan's individual setup, implementation, testing and evidence documentation is available in:

```text
sprint3/kalyan/README_KALYAN.md
```

### 8.4 Shashank's Individual Contributions and Testing

Shashank's implementation and testing evidence is organised by sprint under the following directories:

```text
sprint1/shashank/
sprint2/shashank/
sprint3/shashank/
```

**Sprint 1**

Shashank's Sprint 1 implementation covers UR02, UR08 and UR11.

The Sprint 1 test module is:

```text
sprint1/shashank/tests/test_sprint1.py
```

Run the Sprint 1 tests using:

```powershell
python -m unittest sprint1.shashank.tests.test_sprint1
```

Verified result (24 December 2026):

- Tests executed: 13
- Failures: 0
- Errors: 0
- Result: OK

**Sprint 2**

Shashank's Sprint 2 implementation covers UR15, UR16 and UR19.

The Sprint 2 test module is:

```text
sprint2/shashank/tests/test_sprint2.py
```

Run the Sprint 2 tests using:

```powershell
python -m unittest sprint2.shashank.tests.test_sprint2
```

Verified result (24 December 2026):

- Tests executed: 11
- Failures: 0
- Errors: 0
- Result: OK

**Sprint 3**

Shashank's Sprint 3 implementation covers UR31, UR34 and UR40.

The Sprint 3 test module is:

```text
sprint3/shashank/tests/test_sprint3_shashank.py
```

Run the Sprint 3 tests using:

```powershell
python -m unittest sprint3.shashank.tests.test_sprint3_shashank
```

The Sprint 3 tests cover:

- UR31 â€“ Bug search functionality.
- UR34 â€“ Project statistics and summary.
- UR40 â€“ User account administration and role-based access.

Verified result (24 December 2026):

- Tests executed: 11
- Failures: 0
- Errors: 0
- Result: OK

**Additional Measurement and Estimation Evidence**

Shashank contributed to the team's software measurement activities, including PERT time calculations and COCOMO I estimation.

The supporting evidence is maintained in:

```text
sprint2/shashank/pert/PERT_TIME_CALCULATIONS.md
sprint2/shashank/cocomo/COCOMO_I_ESTIMATION.md
```

The PERT calculations provide the activity time estimates used in the team's project scheduling analysis. The COCOMO I document contains the project's estimation calculations.

**Combined Verified Test Execution Summary**

The following results were obtained from the individual test commands executed locally on 24 December 2026:

| Test suite | Tests passed |
|---|---:|
| Sprint 1 | 13 |
| Sprint 2 | 11 |
| Sprint 3 | 11 |
| **Total test executions** | **35** |

All 35 test executions completed successfully with zero reported failures and zero errors.

**Re-running Shashank's Tests**

Run the following commands from the repository root:

```powershell
python -m unittest sprint1.shashank.tests.test_sprint1
python -m unittest sprint2.shashank.tests.test_sprint2
python -m unittest sprint3.shashank.tests.test_sprint3_shashank
```

These commands execute Shashank's individual test suites for Sprints 1, 2 and 3.

### 8.5 Vaishnavi's Individual Contributions and Testing

Vaishnavi's implementation and testing evidence is organised by sprint under the following directories:

```text
sprint1/vaishnavi/
sprint2/vaishnavi/
sprint3/vaishnavi/
```

**Sprint 1**

Vaishnavi's Sprint 1 implementation covers UR03, UR07 and UR12.

The Sprint 1 test module is:

```text
sprint1/vaishnavi/tests/test_sprint1.py
```

Run the Sprint 1 tests using:

```powershell
python -m unittest sprint1.vaishnavi.tests.test_sprint1
```

Verified result (24 December 2026):

- Tests executed: 19
- Failures: 0
- Errors: 0
- Result: OK

**Sprint 2**

Vaishnavi's Sprint 2 implementation covers UR17, UR33 and UR35.

The Sprint 2 test module is:

```text
sprint2/vaishnavi/tests/test_sprint2.py
```

Run the Sprint 2 tests using:

```powershell
python -m unittest sprint2.vaishnavi.tests.test_sprint2
```

Verified result (24 December 2026):

- Tests executed: 21
- Failures: 0
- Errors: 0
- Result: OK

**Sprint 3**

Vaishnavi's Sprint 3 implementation covers UR36, UR38 and UR39.

The Sprint 3 test directory contains the following test modules:

- `test_sprint3.py`
- `test_additional_sprint3.py`
- `test_random_sprint3.py`

These files are located in:

```text
sprint3/vaishnavi/tests/
```

Run all three Sprint 3 test modules together using:

```powershell
python -m unittest sprint3.vaishnavi.tests.test_sprint3 sprint3.vaishnavi.tests.test_additional_sprint3 sprint3.vaishnavi.tests.test_random_sprint3
```

The Sprint 3 tests cover:

- UR36 â€“ Authentication and token validation.
- UR38 â€“ Bug report API input validation.
- UR39 â€“ Project data isolation and access control.

The random testing module also checks multiple valid and invalid input variations and project access scenarios.

Verified result (24 December 2026):

- Tests executed: 30
- Failures: 0
- Errors: 0
- Result: OK

**Additional Measurement and Estimation Evidence**

Vaishnavi contributed to the team's planning and estimation activities, including Planning Poker, PERT network diagram preparation and critical path analysis.

The supporting PERT evidence is maintained in:

```text
sprint2/vaishnavi/PERT DIAGRAM.docx
sprint2/vaishnavi/PERT_EVIDENCE.md
sprint3/vaishnavi/pert_analysis/PERT_CRITICAL_PATH_ANALYSIS.md
sprint3/vaishnavi/pert_analysis/PERT_NETWORK_DIAGRAM.docx
```

The Sprint 3 critical path analysis documents the activity estimates, network relationships, critical path and project duration calculations.

**Combined Verified Test Execution Summary**

The following results were obtained from the individual test commands executed locally on 24 December 2026:

| Test suite | Tests passed |
|---|---:|
| Sprint 1 | 19 |
| Sprint 2 | 21 |
| Sprint 3 | 30 |
| **Total test executions** | **70** |

All 70 test executions completed successfully with zero reported failures and zero errors.

**Re-running Vaishnavi's Tests**

Run the following commands from the repository root:

```powershell
python -m unittest sprint1.vaishnavi.tests.test_sprint1
python -m unittest sprint2.vaishnavi.tests.test_sprint2
python -m unittest sprint3.vaishnavi.tests.test_sprint3 sprint3.vaishnavi.tests.test_additional_sprint3 sprint3.vaishnavi.tests.test_random_sprint3
```

These commands execute Vaishnavi's individual test suites for Sprints 1, 2 and 3.

### 8.6 Team Acceptance Testing

The team acceptance testing evidence is available under:

```text
sprint2/kalyan/team_testing/
```

The acceptance test module can be executed using:

```powershell
python -m unittest sprint2.kalyan.team_testing.test_team_acceptance
```

The verified acceptance test result is:

- Tests executed: 60
- Failures: 0
- Errors: 0
- Result: OK

This is team-level acceptance testing evidence and is reported separately from the individual sprint testing results.

### 8.7 Coverage Testing

Coverage.py is used to measure statement and branch coverage.

Kalyan's individual implementation coverage command is:

```powershell
python -m coverage run --branch --source=sprint1/kalyan/implementation,sprint2/kalyan/implementation,sprint3/kalyan/implementation -m unittest sprint1.kalyan.tests.test_sprint1 sprint2.kalyan.tests.test_sprint2 sprint3.kalyan.tests.test_sprint3 sprint3.kalyan.tests.test_random_sprint3 sprint3.kalyan.tests.test_white_box_sprint3 sprint3.kalyan.tests.test_concolic_sprint3 sprint3.kalyan.integration.test_integration_sprint1_to_3
```

Generate the coverage report using:

```powershell
python -m coverage report -m
```

The coverage scope and results should be interpreted according to the implementation directories included in the command.

## 9. Sprint-wise Implementation Evidence

### 9.1 Sprint 1

Sprint 1 implementation and supporting evidence are organised under:

```text
sprint1/
```

Each team member has an individual directory containing their implementation, tests, results, contributions and user-story evidence.

Sprint 1 user-story allocation:

| Team Member | User Stories |
|---|---|
| Chethan | UR01, UR04, UR05 |
| Kalyan | UR14, UR18, UR20, UR21, UR22 |
| Shashank | UR02, UR08, UR11 |
| Vaishnavi | UR03, UR07, UR12 |

Sprint 1 burndown evidence is maintained under:

```text
sprint1/burndown/
```

### 9.2 Sprint 2

Sprint 2 implementation and evidence are organised under:

```text
sprint2/
```

Sprint 2 user-story allocation:

| Team Member | User Stories |
|---|---|
| Chethan | UR06, UR09, UR10 |
| Kalyan | UR23, UR24, UR25, UR26 |
| Shashank | UR15, UR16, UR19 |
| Vaishnavi | UR17, UR33, UR35 |

Sprint 2 contains additional measurement and estimation documentation, including PERT, COCOMO and EVM evidence.

Sprint 2 burndown evidence is maintained under:

```text
sprint2/burndown/
```

### 9.3 Sprint 3

Sprint 3 implementation and evidence are organised under:

```text
sprint3/
```

Sprint 3 user-story allocation:

| Team Member | User Stories |
|---|---|
| Chethan | UR13, UR32, UR37 |
| Kalyan | UR27, UR28, UR29, UR30 |
| Shashank | UR31, UR34, UR40 |
| Vaishnavi | UR36, UR38, UR39 |

Sprint 3 includes additional implementation, integration, testing and final measurement evidence.

Sprint 3 burndown evidence is maintained under:

```text
sprint3/burndown/
```

## 10. Software Measurement Evidence

The repository contains supporting documentation for the software measurement and estimation activities carried out during the project.

### 10.1 CMMI Level 2

CMMI Level 2 documentation is available under:

```text
docs/cmmi_level_2/
```

The documentation covers the following process areas:

- Requirements Management (REQM)
- Project Planning (PP)
- Project Monitoring and Control (PMC)
- Configuration Management (CM)
- Measurement and Analysis (MA)
- Process and Product Quality Assurance (PPQA)

The consolidated audit documentation is:

```text
docs/cmmi_level_2/FINAL_CMMI_LEVEL_2_AUDIT.md
```

### 10.2 Burndown and Team Velocity

Sprint burndown evidence:

```text
sprint1/burndown/
sprint2/burndown/
sprint3/burndown/
```

Team velocity documentation:

```text
docs/measurement/velocity/Team_Velocity_Evidence.md
docs/measurement/velocity/Team_Velocity_Chart.png
docs/measurement/burndown/team_velocity_sprints_1_to_3.png
```

### 10.3 PERT Analysis

PERT calculation evidence:

```text
sprint2/shashank/pert/PERT_TIME_CALCULATIONS.md
```

PERT diagram and supporting evidence:

```text
sprint2/vaishnavi/PERT DIAGRAM.docx
sprint2/vaishnavi/PERT_EVIDENCE.md
```

Final PERT critical path analysis:

```text
sprint3/vaishnavi/pert_analysis/PERT_CRITICAL_PATH_ANALYSIS.md
sprint3/vaishnavi/pert_analysis/PERT_NETWORK_DIAGRAM.docx
```

### 10.4 COCOMO I

COCOMO I estimation evidence:

```text
sprint2/shashank/cocomo/COCOMO_I_ESTIMATION.md
```

### 10.5 COCOMO II

COCOMO II estimation and size measurement evidence:

```text
sprint3/kalyan/cocomo/COCOMO_II_FINAL_ESTIMATION.md
sprint3/kalyan/cocomo/measure_size.py
sprint3/kalyan/cocomo/SIZE_MEASUREMENT.txt
```

### 10.6 Earned Value Management

Sprint 1 and Sprint 2 EVM evidence:

```text
sprint2/kalyan/evm/TEAM_EVM_SPRINT1_SPRINT2.md
sprint2/kalyan/evm/EARNED_VALUE_MANAGEMENT.md
```

Final EVM evidence:

```text
sprint3/kalyan/evm/EARNED_VALUE_MANAGEMENT_FINAL.md
```

## 11. Team Testing Evidence

The team testing documentation is maintained under:

```text
team_testing/
```

The consolidated testing evidence is:

```text
team_testing/FINAL_TESTING_EVIDENCE.md
```

Additional testing documentation includes:

**Black-box testing**

```text
team_testing/results/TEAM_BLACK_BOX_TEST_RUN.txt
```

**Symbolic execution**

```text
team_testing/symbolic_execution/TEAM_SYMBOLIC_EXECUTION_REPORT.md
team_testing/symbolic_execution/test_symbolic_password.py
team_testing/results/TEAM_SYMBOLIC_EXECUTION_RUN.txt
```

**Concolic testing**

```text
team_testing/concolic_testing/TEAM_CONCOLIC_TESTING_REPORT.md
team_testing/concolic_testing/team_concolic_password.py
team_testing/results/TEAM_CONCOLIC_TEST_RUN.txt
```

**White-box testing**

```text
team_testing/white_box/TEAM_WHITE_BOX_TESTING.md
team_testing/results/.coverage_whitebox
```

These files provide supporting evidence for the testing activities carried out during development.

## 12. Individual Contribution Documentation

Individual contributions and supporting evidence are organised within the relevant sprint and team-member directories.

The implementation and testing evidence for all four team members can be located within their respective directories under:

```text
sprint1/
sprint2/
sprint3/
```

The directories contain the relevant implementation files, test modules, testing evidence and supporting documentation for each member's allocated user stories.

Additional individual and measurement documentation includes:

```text
sprint3/kalyan/README_KALYAN.md
sprint2/shashank/pert/PERT_TIME_CALCULATIONS.md
sprint2/shashank/cocomo/COCOMO_I_ESTIMATION.md
sprint2/vaishnavi/PERT_EVIDENCE.md
sprint3/vaishnavi/pert_analysis/PERT_CRITICAL_PATH_ANALYSIS.md
```

Team-level documentation and shared evidence are maintained under:

```text
docs/
team_testing/
```

## 13. Final Submission and ZIP Package

The final submission package should contain the application source code, requirements documentation, sprint implementation and testing evidence, team testing documentation and software measurement evidence required by the assignment.

Before creating the submission ZIP, verify:

1. The root README is present.
2. `requirements.txt` is included.
3. `USER_REQUIREMENTS.md` is included.
4. The shared application source under `src/bug_tracker/` is included.
5. All required Sprint 1, Sprint 2 and Sprint 3 directories are included.
6. Individual implementation and testing evidence is included.
7. Team testing evidence is included.
8. CMMI and measurement documentation is included.
9. The ZIP can be extracted successfully.
10. The application can be started from the extracted project.
11. The required tests can be executed from the extracted project.

The submission archive should remain below the assignment's 50 MB size limit.

Generated local files, virtual environments, Python cache directories and temporary backup files should be excluded where they are not required for the submission.

## 14. Additional Notes

- Run Python commands from the repository root unless otherwise specified.
- Activate the virtual environment before installing dependencies or executing tests.
- The Flask development server is intended for local project execution and demonstration.
- The SQLite database is generated locally by the application.
- Refer to the relevant sprint directories for individual implementation and testing evidence.
- Refer to `team_testing/` and `docs/` for consolidated testing and measurement documentation.
