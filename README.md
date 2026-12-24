# Software Bug Tracking and Reporting Tool

**CO7095 – Software Measurement and Quality Assurance**  
**Group Project | Academic Year 2026–2027**

| Project information | Details |
|---|---|
| Module | CO7095 – Software Measurement and Quality Assurance |
| Project | Software Bug Tracking and Reporting Tool |
| Academic Year | 2026–2027 |
| Submission Date | 4 January 2027 |

---

## 1. Project Overview

The Software Bug Tracking and Reporting Tool was developed as a group project for the CO7095 Software Measurement and Quality Assurance module.

The aim of the project was to develop an application that supports the reporting, tracking and management of software bugs. The application was built using Python, Flask and SQLite.

Its main functionality includes user registration and authentication, project management, bug reporting, assignment, status updates, comments, searching and reporting.

Development was carried out over three sprints. Each team member was responsible for a set of allocated user stories, with implementation, tests and supporting evidence organised in the repository.

This repository contains the application source code, user requirements, sprint work, testing evidence, project measurements and supporting documentation.

## 2. Team Members and Contributions

The project was completed collaboratively by four team members. User stories were allocated across the three development sprints.

### 2.1 User Story Allocation

| Team Member | Sprint 1 | Sprint 2 | Sprint 3 |
|---|---|---|---|
| Chethan H Bharatesh | UR01, UR04, UR05 | UR06, UR09, UR10 | UR13, UR32, UR37 |
| Kalyan Kolapalli | UR14, UR18, UR20, UR21, UR22 | UR23, UR24, UR25, UR26 | UR27, UR28, UR29, UR30 |
| Shashank Musturu Rammohan | UR02, UR08, UR11 | UR15, UR16, UR19 | UR31, UR34, UR40 |
| Vaishnavi | UR03, UR07, UR12 | UR17, UR33, UR35 | UR36, UR38, UR39 |

### 2.2 Additional Project Responsibilities

Alongside implementation and testing, team members contributed to the project's planning, measurement and quality assurance activities.

- **Chethan H Bharatesh:** CMMI Level 2 documentation, sprint burndown charts, team velocity evidence, symbolic execution and concolic testing.
- **Kalyan Kolapalli:** Earned Value Management (EVM), COCOMO II estimation and supporting project measurement evidence.
- **Shashank Musturu Rammohan:** PERT time calculations and COCOMO I estimation.
- **Vaishnavi:** Planning Poker, PERT network diagram and critical path analysis.

The supporting documentation is maintained alongside the relevant sprint work and in the shared project documentation directories.

## 3. Technologies and Requirements

### 3.1 Technology Stack

| Technology | Use in the project |
|---|---|
| Python | Application development |
| Flask | Web application framework |
| SQLite | Database management |
| unittest | Automated testing |
| Coverage.py | Code and branch coverage measurement |
| Git and GitHub | Source control and team collaboration |

### 3.2 Software Requirements

The following are required to set up and run the project:

- Python 3
- pip
- Python virtual environment
- Flask
- Coverage.py for coverage measurement activities

The project was tested locally using Python 3.12.10, Flask 3.1.3 and Coverage.py 7.18.0.

The application's declared dependency is:

```text
Flask>=3.0,<4.0
```

Coverage.py is installed separately when required for testing.

## 4. Repository Structure

The repository is divided into the main application, shared tests, sprint-specific work, team testing evidence and project documentation.

| Directory or file | Description |
|---|---|
| `src/bug_tracker/` | Main application source code |
| `src/bug_tracker/main.py` | Flask application and route definitions |
| `requirements.txt` | Python dependencies |
| `USER_REQUIREMENTS.md` | User requirements UR01–UR40 |
| `tests/` | Shared application tests |
| `sprint1/` | Sprint 1 implementation and evidence |
| `sprint2/` | Sprint 2 implementation and evidence |
| `sprint3/` | Sprint 3 implementation and evidence |
| `team_testing/` | Shared testing documentation and results |
| `docs/cmmi_level_2/` | CMMI Level 2 documentation |
| `docs/measurement/` | Software measurement evidence |

Each sprint contains separate directories for the four team members:

```text
sprint1/
    chethan/
    kalyan/
    shashank/
    vaishnavi/

sprint2/
    chethan/
    kalyan/
    shashank/
    vaishnavi/

sprint3/
    chethan/
    kalyan/
    shashank/
    vaishnavi/
```

These directories contain the relevant implementation files, test modules and supporting evidence for each member's allocated work.

## 5. Installation and Setup

The project can be set up on a Windows machine using either the submitted ZIP archive or the GitHub repository.

### 5.1 Setting Up the Project from the Submission ZIP

1. Locate the submitted `CO7095_Submission.zip` file.
2. Right-click the ZIP file in Windows File Explorer.
3. Select **Extract All**.
4. Choose a destination folder and extract the project.
5. Open PyCharm.
6. Select **File → Open**.
7. Browse to the extracted `Software_Bug_Tracking_-_Reporting_tool` project folder and open it.
8. Open the PyCharm terminal. Confirm that the terminal is positioned at the project root before running the commands in the following sections.

### 5.2 Cloning the Repository

Alternatively, the project can be obtained from GitHub:

```powershell
git clone https://github.com/chethanhb31052001/Software_Bug_Tracking_-_Reporting_tool.git
cd Software_Bug_Tracking_-_Reporting_tool
```

### 5.3 Create a Virtual Environment

Run the following command from the project root:

```powershell
python -m venv .venv
```

### 5.4 Activate the Environment

```powershell
.venv\Scripts\Activate.ps1
```

If PowerShell prevents script execution, use an appropriate execution policy permitted on the machine or activate the environment using the PyCharm terminal configuration.

### 5.5 Install the Dependencies

```powershell
python -m pip install -r requirements.txt
```

To install Coverage.py for coverage measurement:

```powershell
python -m pip install coverage
```

Once the dependencies are installed, the application and test suites can be run from the repository root.

## 6. Database

The application uses SQLite to store its data.

The database configuration is defined in:

```text
src/bug_tracker/main.py
```

The database file is:

```text
src/bug_tracker/bug_tracker.db
```

The application uses the `initialize_database()` function to create the required tables through SQLite `CREATE TABLE IF NOT EXISTS` statements.

Database initialisation is performed when the application is started using the command in Section 7.

The database is generated locally and excluded from Git using the SQLite entries in `.gitignore`.

## 7. Running the Application

Activate the virtual environment and run the following command from the repository root:

```powershell
python -m src.bug_tracker.main
```

The Flask development server runs at:

```text
http://127.0.0.1:5001
```

Open this address in a web browser to access the application.

To stop the server, press:

```text
Ctrl + C
```

## 8. Running the Tests

Testing was carried out throughout the three development sprints. The repository contains shared application tests as well as individual test suites for each team member.

All commands in this section should be executed from the repository root with the virtual environment activated.

### 8.1 Shared Application Tests

The shared application tests are located in:

```text
tests/
```

The test files include:

```text
test_defect_fixes.py
test_main.py
```

Run the complete shared test suite using:

```powershell
python -m unittest discover -s tests -t . -v
```

**Verified result – 24 December 2026**

| Result | Count |
|---|---:|
| Tests executed | 57 |
| Failures | 0 |
| Errors | 0 |
| Overall result | OK |

### 8.2 Chethan's Implementation and Tests

Chethan's work covers UR01, UR04 and UR05 in Sprint 1, UR06, UR09 and UR10 in Sprint 2, and UR13, UR32 and UR37 in Sprint 3.

The implementation and test files are organised under:

```text
sprint1/chethan/
sprint2/chethan/
sprint3/chethan/
```

**Sprint 1**

Test module:

```text
sprint1/chethan/tests/test_sprint1.py
```

Command:

```powershell
python -m unittest sprint1.chethan.tests.test_sprint1
```

Previously recorded result:

- Tests executed: 15
- Failures: 0
- Errors: 0

**Sprint 2**

Test module:

```text
sprint2/chethan/tests/test_sprint2.py
```

Command:

```powershell
python -m unittest sprint2.chethan.tests.test_sprint2
```

Previously recorded result:

- Tests executed: 13
- Failures: 0
- Errors: 0

**Sprint 3**

The following test modules cover the Sprint 3 implementation:

```text
test_sprint3.py
test_sprint3_random.py
test_sprint3_random_ur13.py
test_sprint3_random_ur37.py
test_white_box_ur13.py
test_white_box_ur32.py
test_white_box_ur37.py
```

They are located in:

```text
sprint3/chethan/tests/
```

Run all seven modules using:

```powershell
python -m unittest sprint3.chethan.tests.test_sprint3 sprint3.chethan.tests.test_sprint3_random sprint3.chethan.tests.test_sprint3_random_ur13 sprint3.chethan.tests.test_sprint3_random_ur37 sprint3.chethan.tests.test_white_box_ur13 sprint3.chethan.tests.test_white_box_ur32 sprint3.chethan.tests.test_white_box_ur37
```

Previously recorded result:

- Tests executed: 45
- Failures: 0
- Errors: 0

Additional concolic testing scripts are available in:

```text
sprint3/chethan/tests/
```

These include:

```text
concolic_ur13.py
concolic_ur32.py
concolic_ur37.py
```

They provide supporting concolic testing evidence and are executed separately from the standard `unittest` command.

**Combined test results**

| Sprint | Tests passed |
|---|---:|
| Sprint 1 | 15 |
| Sprint 2 | 13 |
| Sprint 3 | 45 |
| **Total** | **73** |

These figures represent the reported test executions across the three sprints. The results should be read alongside the corresponding test evidence in each sprint directory.

Chethan also contributed to the team's CMMI Level 2 documentation, burndown and velocity evidence, and symbolic and concolic testing activities. The related shared evidence is maintained in `docs/` and `team_testing/`.

### 8.3 Kalyan's Implementation and Tests

Kalyan's allocated work covers UR14, UR18, UR20, UR21 and UR22 in Sprint 1; UR23, UR24, UR25 and UR26 in Sprint 2; and UR27–UR30 in Sprint 3.

The implementation and testing evidence is organised under:

```text
sprint1/kalyan/
sprint2/kalyan/
sprint3/kalyan/
```

**Sprint 1**

```powershell
python -m unittest sprint1.kalyan.tests.test_sprint1
```

Previously recorded result:

- Tests executed: 30
- Failures: 0
- Errors: 0

**Sprint 2**

```powershell
python -m unittest sprint2.kalyan.tests.test_sprint2
```

Previously recorded result:

- Tests executed: 23
- Failures: 0
- Errors: 0

**Sprint 3**

```powershell
python -m unittest sprint3.kalyan.tests.test_sprint3 sprint3.kalyan.tests.test_random_sprint3 sprint3.kalyan.tests.test_white_box_sprint3 sprint3.kalyan.tests.test_concolic_sprint3
```

Previously recorded result:

- Tests executed: 60
- Failures: 0
- Errors: 0

**Sprint 1–3 integration tests**

```powershell
python -m unittest sprint3.kalyan.integration.test_integration_sprint1_to_3
```

Previously recorded result:

- Tests executed: 7
- Failures: 0
- Errors: 0

**Shared application integration tests**

```powershell
python -m unittest sprint3.kalyan.integration.test_shared_app_ur27_ur30
```

Previously recorded result:

- Tests executed: 13
- Failures: 0
- Errors: 0

**Team acceptance tests**

The team acceptance test module is located under:

```text
sprint2/kalyan/team_testing/
```

Run it using:

```powershell
python -m unittest sprint2.kalyan.team_testing.test_team_acceptance
```

Previously recorded result:

- Tests executed: 60
- Failures: 0
- Errors: 0

The acceptance test result is reported separately because it represents team-level testing rather than Kalyan's individual sprint implementation tests.

**Combined test execution summary**

| Test suite | Test executions |
|---|---:|
| Sprint 1 | 30 |
| Sprint 2 | 23 |
| Sprint 3 | 60 |
| Sprint 1–3 integration | 7 |
| Shared application integration | 13 |
| Team acceptance | 60 |
| **Total** | **193** |

These figures represent the sum of the results from the listed commands, not the number of unique test cases. The 60 team acceptance executions are included in the overall total but remain separate from the individual and integration results.

**Additional measurement evidence**

Kalyan contributed to the team's Earned Value Management and COCOMO II estimation work. The supporting files include:

```text
sprint2/kalyan/evm/TEAM_EVM_SPRINT1_SPRINT2.md
sprint2/kalyan/evm/EARNED_VALUE_MANAGEMENT.md
sprint3/kalyan/evm/EARNED_VALUE_MANAGEMENT_FINAL.md
sprint3/kalyan/cocomo/COCOMO_II_FINAL_ESTIMATION.md
sprint3/kalyan/cocomo/measure_size.py
sprint3/kalyan/cocomo/SIZE_MEASUREMENT.txt
```

Additional setup and contribution documentation:

```text
sprint3/kalyan/README_KALYAN.md
```

### 8.4 Shashank's Implementation and Tests

Shashank's allocated work covers UR02, UR08 and UR11 in Sprint 1, UR15, UR16 and UR19 in Sprint 2, and UR31, UR34 and UR40 in Sprint 3.

His work is organised under:

```text
sprint1/shashank/
sprint2/shashank/
sprint3/shashank/
```

**Sprint 1**

```powershell
python -m unittest sprint1.shashank.tests.test_sprint1
```

Previously recorded result:

- Tests executed: 13
- Failures: 0
- Errors: 0

**Sprint 2**

```powershell
python -m unittest sprint2.shashank.tests.test_sprint2
```

Previously recorded result:

- Tests executed: 11
- Failures: 0
- Errors: 0

**Sprint 3**

Test module:

```text
sprint3/shashank/tests/test_sprint3_shashank.py
```

Run:

```powershell
python -m unittest sprint3.shashank.tests.test_sprint3_shashank
```

The tests cover:

- UR31 – Bug search functionality.
- UR34 – Project statistics and summaries.
- UR40 – User account administration and role-based access.

**Verified result – 24 December 2026**

- Tests executed: 11
- Failures: 0
- Errors: 0

**Combined test results**

| Sprint | Tests passed |
|---|---:|
| Sprint 1 | 13 |
| Sprint 2 | 11 |
| Sprint 3 | 11 |
| **Total** | **35** |

These figures represent the reported test executions across the three sprints. The Sprint 3 result was rerun on 24 December 2026; the earlier sprint results are previously recorded results.

**Additional measurement evidence**

Shashank contributed to the team's PERT time calculations and COCOMO I estimation.

The supporting documents are:

```text
sprint2/shashank/pert/PERT_TIME_CALCULATIONS.md
sprint2/shashank/cocomo/COCOMO_I_ESTIMATION.md
```

To rerun all three test suites:

```powershell
python -m unittest sprint1.shashank.tests.test_sprint1
python -m unittest sprint2.shashank.tests.test_sprint2
python -m unittest sprint3.shashank.tests.test_sprint3_shashank
```

### 8.5 Vaishnavi's Implementation and Tests

Vaishnavi's allocated work covers UR03, UR07 and UR12 in Sprint 1, UR17, UR33 and UR35 in Sprint 2, and UR36, UR38 and UR39 in Sprint 3.

Her work is organised under:

```text
sprint1/vaishnavi/
sprint2/vaishnavi/
sprint3/vaishnavi/
```

**Sprint 1**

```powershell
python -m unittest sprint1.vaishnavi.tests.test_sprint1
```

Previously recorded result:

- Tests executed: 19
- Failures: 0
- Errors: 0

**Sprint 2**

```powershell
python -m unittest sprint2.vaishnavi.tests.test_sprint2
```

Previously recorded result:

- Tests executed: 21
- Failures: 0
- Errors: 0

**Sprint 3**

The Sprint 3 test modules are:

```text
test_sprint3.py
test_additional_sprint3.py
test_random_sprint3.py
```

They are located in:

```text
sprint3/vaishnavi/tests/
```

Run all three modules using:

```powershell
python -m unittest sprint3.vaishnavi.tests.test_sprint3 sprint3.vaishnavi.tests.test_additional_sprint3 sprint3.vaishnavi.tests.test_random_sprint3
```

The tests cover:

- UR36 – Authentication and token validation.
- UR38 – Bug report API input validation.
- UR39 – Project data isolation and access control.

The random testing module also checks different valid and invalid inputs and project access scenarios.

Previously recorded result:

- Tests executed: 30
- Failures: 0
- Errors: 0

**Combined test results**

| Sprint | Tests passed |
|---|---:|
| Sprint 1 | 19 |
| Sprint 2 | 21 |
| Sprint 3 | 30 |
| **Total** | **70** |

These figures represent the reported test executions across the three sprints.

**Additional planning and estimation evidence**

Vaishnavi contributed to Planning Poker, PERT network diagram preparation and critical path analysis.

The supporting documents include:

```text
sprint2/vaishnavi/PERT DIAGRAM.docx
sprint2/vaishnavi/PERT_EVIDENCE.md
sprint3/vaishnavi/pert_analysis/PERT_CRITICAL_PATH_ANALYSIS.md
sprint3/vaishnavi/pert_analysis/PERT_NETWORK_DIAGRAM.docx
```

To rerun all three test suites:

```powershell
python -m unittest sprint1.vaishnavi.tests.test_sprint1
python -m unittest sprint2.vaishnavi.tests.test_sprint2
python -m unittest sprint3.vaishnavi.tests.test_sprint3 sprint3.vaishnavi.tests.test_additional_sprint3 sprint3.vaishnavi.tests.test_random_sprint3
```

### 8.6 Coverage Measurement

Coverage.py can be used to measure statement and branch coverage.

The following command measures coverage for Kalyan's individual implementation directories and the listed test suites:

```powershell
python -m coverage run --branch --source=sprint1/kalyan/implementation,sprint2/kalyan/implementation,sprint3/kalyan/implementation -m unittest sprint1.kalyan.tests.test_sprint1 sprint2.kalyan.tests.test_sprint2 sprint3.kalyan.tests.test_sprint3 sprint3.kalyan.tests.test_random_sprint3 sprint3.kalyan.tests.test_white_box_sprint3 sprint3.kalyan.tests.test_concolic_sprint3 sprint3.kalyan.integration.test_integration_sprint1_to_3
```

Generate the report using:

```powershell
python -m coverage report -m
```

The reported coverage applies to the implementation directories specified in the command. It should not be interpreted as whole-project coverage.

Before relying on this command, confirm that the three implementation directories named in `--source` exist in the submitted project.

## 9. Sprint Development Evidence

The three sprints contain the implementation and supporting evidence produced during development.

### 9.1 Sprint 1

Sprint 1 work is maintained under:

```text
sprint1/
```

The user-story allocation was:

| Team member | User stories |
|---|---|
| Chethan | UR01, UR04, UR05 |
| Kalyan | UR14, UR18, UR20, UR21, UR22 |
| Shashank | UR02, UR08, UR11 |
| Vaishnavi | UR03, UR07, UR12 |

The sprint directories contain the relevant implementation files, tests and supporting evidence.

Sprint 1 burndown evidence is referenced under:

```text
sprint1/burndown/
```

### 9.2 Sprint 2

Sprint 2 work is maintained under:

```text
sprint2/
```

The user-story allocation was:

| Team member | User stories |
|---|---|
| Chethan | UR06, UR09, UR10 |
| Kalyan | UR23, UR24, UR25, UR26 |
| Shashank | UR15, UR16, UR19 |
| Vaishnavi | UR17, UR33, UR35 |

Sprint 2 also contains supporting PERT, COCOMO and EVM documentation.

Sprint 2 burndown evidence is referenced under:

```text
sprint2/burndown/
```

### 9.3 Sprint 3

Sprint 3 work is maintained under:

```text
sprint3/
```

The user-story allocation was:

| Team member | User stories |
|---|---|
| Chethan | UR13, UR32, UR37 |
| Kalyan | UR27, UR28, UR29, UR30 |
| Shashank | UR31, UR34, UR40 |
| Vaishnavi | UR36, UR38, UR39 |

Sprint 3 includes the final implementation, integration tests, additional testing activities and measurement evidence.

Sprint 3 burndown evidence is referenced under:

```text
sprint3/burndown/
```

## 10. Software Measurement and CMMI Evidence

The repository contains documentation for the project's software measurement, estimation and quality assurance activities.

### 10.1 CMMI Level 2

CMMI Level 2 documentation is maintained under:

```text
docs/cmmi_level_2/
```

The six process areas covered are:

1. Requirements Management (REQM)
2. Project Planning (PP)
3. Project Monitoring and Control (PMC)
4. Configuration Management (CM)
5. Measurement and Analysis (MA)
6. Process and Product Quality Assurance (PPQA)

The consolidated audit document is:

```text
docs/cmmi_level_2/FINAL_CMMI_LEVEL_2_AUDIT.md
```

### 10.2 Burndown and Team Velocity

The repository includes sprint burndown and team velocity evidence.

Team velocity documentation:

```text
docs/measurement/velocity/Team_Velocity_Evidence.md
docs/measurement/velocity/Team_Velocity_Chart.png
docs/measurement/burndown/team_velocity_sprints_1_to_3.png
```

### 10.3 PERT Analysis

PERT calculations:

```text
sprint2/shashank/pert/PERT_TIME_CALCULATIONS.md
```

PERT diagram and supporting evidence:

```text
sprint2/vaishnavi/PERT DIAGRAM.docx
sprint2/vaishnavi/PERT_EVIDENCE.md
```

Final critical path analysis:

```text
sprint3/vaishnavi/pert_analysis/PERT_CRITICAL_PATH_ANALYSIS.md
sprint3/vaishnavi/pert_analysis/PERT_NETWORK_DIAGRAM.docx
```

### 10.4 COCOMO I

The COCOMO I estimation is documented in:

```text
sprint2/shashank/cocomo/COCOMO_I_ESTIMATION.md
```

### 10.5 COCOMO II

The COCOMO II estimation and size measurement files are:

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

In addition to the individual sprint tests, the team carried out further testing activities. The shared evidence is maintained under:

```text
team_testing/
```

The consolidated testing document is:

```text
team_testing/FINAL_TESTING_EVIDENCE.md
```

The repository also contains evidence for the following testing activities.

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

These documents and result files provide supporting evidence for the team's testing activities.

## 12. Individual and Shared Documentation

Each team member's implementation and testing work can be found in their respective directories under:

```text
sprint1/
sprint2/
sprint3/
```

These directories provide the implementation and test evidence for the user stories allocated to each member.

Additional documentation includes:

```text
sprint3/kalyan/README_KALYAN.md
sprint2/shashank/pert/PERT_TIME_CALCULATIONS.md
sprint2/shashank/cocomo/COCOMO_I_ESTIMATION.md
sprint2/vaishnavi/PERT_EVIDENCE.md
sprint3/vaishnavi/pert_analysis/PERT_CRITICAL_PATH_ANALYSIS.md
```

Shared project documentation is maintained under:

```text
docs/
team_testing/
```

## 13. Preparing the Final Submission

The final submission package should contain the application source code and the supporting documentation required by the assignment.

Before creating the ZIP archive, check that it includes:

- The root README.
- `requirements.txt`.
- `USER_REQUIREMENTS.md`.
- The shared application source under `src/bug_tracker/`.
- The required Sprint 1, Sprint 2 and Sprint 3 directories.
- Individual implementation and testing evidence.
- Team testing documentation and results.
- CMMI Level 2 documentation.
- Software measurement and estimation evidence.

After creating the archive, check the following:

1. The ZIP is below the 50 MB assignment limit.
2. The archive can be extracted successfully.
3. The extracted project can be opened in PyCharm.
4. The application starts from the extracted project.
5. The required dependencies can be installed.
6. The relevant test commands can be executed.

Virtual environments, Python cache directories, generated local databases and temporary backup files should not be included unless specifically required by the assignment.

## 14. Additional Notes

- Run commands from the repository root unless stated otherwise.
- Activate the virtual environment before installing dependencies or running tests.
- The Flask development server is intended for local project execution and demonstration.
- The SQLite database is generated locally by the application.
- Individual implementation and testing evidence is organised by sprint and team member.
- Shared testing and measurement evidence can be found under `team_testing/` and `docs/`.
