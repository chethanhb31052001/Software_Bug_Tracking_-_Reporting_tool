**Sprint 2 – Individual Contributions**



**Module: CO7095 Software Measurement and QA**



Contributor: Vaishnavi Morsu



Sprint: Sprint 2 (24 November – 14 December 2026)



Evidence verification date: 9 December 2026



**1. Assigned User Stories**



My assigned Sprint 2 requirements were:



\- UR17 – Include Bug Environment Details.

\- UR33 – Filter Bugs by Severity and Priority.

\- UR35 – Export Bugs to CSV.



2\. Individual Implementation Contributions



Prepared individual implementation evidence for the three assigned user stories using the shared project source code.



&#x20;**UR17 – Include Bug Environment Details**



File: sprint2/vaishnavi/implementation/UR17\_Implementation.py`



\- Included environment information when submitting a bug report.

\- Stored environment details in the SQLite database.

\- Supported updating existing environment information.

\- Supported retrieving stored environment details.

\- Prepared a standalone demonstration of environment storage and retrieval.



UR33 – Filter Bugs by Severity and Priority



File:`sprint2/vaishnavi/implementation/UR33\_Implementation.py`



\- Implemented filtering based on bug severity and priority.

\- Supported low, medium, high and critical severity levels.

\- Supported low, normal, high and urgent priority levels.

\- Rejected unsupported severity and priority values.

\- Used parameterised SQL queries to retrieve matching bug reports.

\- Prepared an extracted implementation for local execution.



**UR35 – Export Bugs to CSV**



File: `sprint2/vaishnavi/implementation/UR35\_Implementation.py`



\- Retrieved bug reports belonging to the selected project.

\- Generated CSV files using Python's csv module.

\- Included column headings and available bug records.

\- Supported CSV generation for projects without bug records.

\- Returned downloadable CSV files with the correct content type.

\- Included authentication and project membership checks in the extracted implementation.



**3. Individual Testing Contributions**



Source test file: `test\_main.py`



Identified relevant test cases for my assigned user stories using Python's unittest framework.



| User story | Relevant test cases | Passed | Failed |

| --- | ---: | --- | --- |

| UR17 – Include Bug Environment Details | 1 | Pending | Pending |

| UR33 – Filter Bugs by Severity and Priority | 2 | Pending | Pending |

| UR35 – Export Bugs to CSV | 2 | Pending | Pending |

| \*\*Total\*\* | \*\*5\*\* | \*\*Pending\*\* | \*\*Pending\*\* |



**UR17 – Relevant Test Case**



\- `test\_member\_can\_view\_and\_edit\_bug\_details`



**UR33 – Relevant Test Cases**



\- `test\_search\_filters\_and\_profile\_validation`

\- `test\_bug\_search\_rejects\_invalid\_severity`



**UR35 – Relevant Test Cases**



\- `test\_member\_can\_export\_bugs\_as\_csv`

\- `test\_empty\_project\_csv\_contains\_headers`



Execution command:



&#x20;   python -m unittest test\_main -k test\_member\_can\_view\_and\_edit\_bug\_details -k test\_search\_filters\_and\_profile\_validation -k test\_bug\_search\_rejects\_invalid\_severity -k test\_member\_can\_export\_bugs\_as\_csv -k test\_empty\_project\_csv\_contains\_headers -v



**Local Execution Evidence**



\- UR17 standalone demonstration executed successfully.

\- UR33 Flask application started successfully.

\- UR35 Flask application started successfully.

\- Integrated test execution results remain pending confirmation.



**Shared Project Test Results**



The shared project test execution reported by Chethan on 4 December 2026 recorded:



\- Tests run: 50

\- Passed: 50

\- Failed: 0

\- Errors: 0

\- Execution time: 8.062 seconds



These results represent the complete shared project test suite rather than tests written exclusively for my assigned requirements.



**4. Documentation Contributions**



I prepared the following individual Sprint 2 evidence:



\- `user\_stories/` – Assigned user stories and acceptance criteria.

\- `implementation/` – Individual implementation documentation for UR17, UR33 and UR35.

\- `implementation/UR17\_Implementation.py` – Environment details demonstration.

\- `implementation/UR33\_Implementation.py` – Severity and priority filtering evidence.

\- `implementation/UR35\_Implementation.py` – CSV export evidence.

\- `results/` – Sprint 2 test execution documentation.



The implementation documents contain relevant code excerpts, functionality explanations and associated test cases.



**5. Conclusion**



My Sprint 2 contributions focus on the implementation, testing evidence and documentation of UR17, UR33 and UR35.



These requirements improve the bug tracking system by supporting detailed environment information, efficient bug filtering and CSV report generation.



Local execution evidence has been collected, and five relevant integrated test cases have been identified for verification.



