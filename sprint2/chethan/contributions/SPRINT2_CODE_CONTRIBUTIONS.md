\# Sprint 2 — Individual Contribution Evidence



\*\*Contributor:\*\* Chethan  

\*\*Sprint:\*\* Sprint 2  

\*\*Period:\*\* 24 November – 14 December 2026  

\*\*Verification date:\*\* 4 December 2026



\## 1. Assigned User Stories



My assigned Sprint 2 requirements were:



\- UR06 — Protect account passwords.

\- UR09 — List my projects.

\- UR10 — Update a project.



\## 2. Implementation and Verification Work



I inspected and documented the shared implementation relating to my assigned requirements.



\- UR06: Reviewed password hashing and verification using PBKDF2-HMAC-SHA256 and password comparison.

\- UR09: Reviewed authenticated project listing and membership-based filtering.

\- UR09: Strengthened the project-list test to verify that two users cannot see each other's projects.

\- UR10: Reviewed project creator permissions and project update validation.



\## 3. Testing Evidence



Individually verified earlier:



\- UR06 password storage test — Passed.

\- UR09 project-list visibility test — Passed.

\- UR10 project update test — Passed.



Full shared project test suite:



\- Command: `python -m unittest test\_main -v`

\- Total tests: 50

\- Passed: 50

\- Failed: 0

\- Errors: 0

\- Execution time: 8.062 seconds



\## 4. Documentation Prepared



\- Sprint 2 assigned user stories.

\- UR06 password security implementation.

\- UR09 project listing implementation.

\- UR10 project update implementation.

\- Sprint 2 test cases.

\- Sprint 2 test execution results.



\## 5. Attribution Note



The application and test suite are shared project files. This document records the requirements reviewed, test improvement and verification work completed. It does not claim sole authorship of shared application code.

