

\# Sprint 1 Test Cases — Chethan



\*\*Module:\*\* CO7095 Software Measurement and QA  

\*\*Project:\*\* Software Bug Tracking and Reporting Tool  

\*\*Sprint:\*\* Sprint 1  

\*\*Assigned user stories:\*\* UR01, UR04, UR05



\## 1. UR01 — Register an account



| Test ID | Test scenario | Expected result | Related test method |

|---|---|---|---|

| UR01-TC01 | Register a new user with valid details | Account created; HTTP 201 | `test\_member\_can\_view\_project\_and\_project\_list` |

| UR01-TC02 | Register using an existing email address | Registration rejected; HTTP 409 | `test\_duplicate\_email\_is\_rejected` |

| UR01-TC03 | Register with an invalid email and short password | Registration rejected; HTTP 400 | `test\_user\_registration\_rejects\_invalid\_input` |

| UR01-TC04 | Submit malformed JSON or incorrect data types | Registration rejected; HTTP 400 | `test\_registration\_and\_login\_reject\_invalid\_inputs` |



\## 2. UR04 — View my profile



| Test ID | Test scenario | Expected result | Related test method |

|---|---|---|---|

| UR04-TC01 | Authenticated user requests their profile | Own profile returned; HTTP 200 | `test\_user\_can\_view\_and\_update\_own\_profile` |

| UR04-TC02 | User requests a protected profile without login | Request rejected; HTTP 401 | `test\_protected\_routes\_reject\_requests\_without\_login` |

| UR04-TC03 | User submits an invalid or expired authentication token | Request rejected; HTTP 401 | `test\_protected\_routes\_reject\_invalid\_bearer\_token`, `test\_protected\_routes\_reject\_expired\_token` |



\## 3. UR05 — Update my profile name



| Test ID | Test scenario | Expected result | Related test method |

|---|---|---|---|

| UR05-TC01 | Authenticated user updates their name with valid text | Name updated; HTTP 200 | `test\_user\_can\_view\_and\_update\_own\_profile` |

| UR05-TC02 | User submits a blank or whitespace-only name | Update rejected; HTTP 400 | `test\_search\_filters\_and\_profile\_validation` |

| UR05-TC03 | User submits malformed JSON | Update rejected; HTTP 400 | `test\_search\_filters\_and\_profile\_validation` |

| UR05-TC04 | User attempts an update without authentication | Request rejected; HTTP 401 | `test\_protected\_routes\_reject\_requests\_without\_login` |



\## 4. Test evidence notes



\- The test scenarios above are mapped to existing methods in the shared project test suite.

\- Expected HTTP responses are based on the inspected test assertions.

\- The project-wide test execution result is recorded separately in `results/SPRINT1\_TEST\_RESULTS.md`.

\- These test cases document coverage; they do not imply that each test was individually authored by me.



