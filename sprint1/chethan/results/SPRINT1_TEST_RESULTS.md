

\# Sprint 1 Test Results — Chethan



\*\*Module:\*\* CO7095 Software Measurement and QA  

\*\*Project:\*\* Software Bug Tracking and Reporting Tool  

\*\*Sprint:\*\* Sprint 1 (2–23 November 2026)  

\*\*Evidence verification date:\*\* 4 December 2026



\## 1. Test execution summary



The project test suite was executed from the repository root using:



```powershell

python -m unittest test\_main -v

```



Execution result:



| Metric | Result |

|---|---:|

| Total tests executed | 50 |

| Passed | 50 |

| Failed | 0 |

| Errors | 0 |

| Execution time | 11.661 seconds |

| Overall result | PASS |



The complete test suite finished successfully with the output `OK`.



\*\*Scope note:\*\* This is the project-wide test-suite result. It is not a claim that all 50 tests belong to my assigned Sprint 1 user stories.



\## 2. Relevant Sprint 1 test evidence



\### UR01 — Register an account



Relevant test methods identified:



\- `test\_member\_can\_view\_project\_and\_project\_list` — registers a second user and verifies HTTP 201, followed by a successful login.

\- `test\_duplicate\_email\_is\_rejected` — verifies HTTP 409 for an existing email.

\- `test\_user\_registration\_rejects\_invalid\_input` — verifies HTTP 400 for invalid email and a short password.

\- `test\_registration\_and\_login\_reject\_invalid\_inputs` — checks malformed JSON and incorrect data types.



\### UR04 — View my profile



Relevant test methods identified:



\- `test\_user\_can\_view\_and\_update\_own\_profile` — retrieves the authenticated user's profile and verifies HTTP 200.

\- `test\_protected\_routes\_reject\_requests\_without\_login` — checks that protected routes reject unauthenticated requests.



\### UR05 — Update my profile name



Relevant test methods identified:



\- `test\_user\_can\_view\_and\_update\_own\_profile` — updates the profile name and verifies that the updated name is returned.

\- `test\_search\_filters\_and\_profile\_validation` — checks rejection of malformed JSON and a blank profile name.



\## 3. Evidence and attribution



The tests listed above were identified in the shared project test file `test\_main.py`.



The full project test suite was executed successfully in the repository working copy on 4 December 2026.



This document records test coverage and execution evidence. It does not claim that every listed test or shared implementation was individually authored by me.



