\# UR09 — List My Projects Implementation



\*\*User story:\*\* UR09 — List my projects  

\*\*Endpoint:\*\* `GET /projects`  

\*\*Source file inspected:\*\* Shared project `main.py`  

\*\*Verification date:\*\* 4 December 2026



\## Implementation overview



The application allows authenticated users to retrieve projects they belong to.



The implementation:



1\. Requires a valid authenticated session.

2\. Retrieves the authenticated user's ID from the session.

3\. Queries the projects table using the project membership relationship.

4\. Uses the project\_members table to identify project membership.

5\. Filters results using the authenticated user's ID.

6\. Returns only projects associated with that user.

7\. Returns an empty project list when the user has no project memberships.



\## Testing and verification



The relevant test is:



`test\_member\_can\_view\_project\_and\_project\_list`



The test was strengthened to verify project visibility isolation:



\- Creates two users.

\- Creates projects belonging to the respective users.

\- Checks that each user can see their own project.

\- Checks that each user cannot see the other user's project.



\*\*Result:\*\* The strengthened test passed individually.



The full shared project test suite also passed with 50 tests, 0 failures and 0 errors.



\## Improvement made



The test was improved to provide explicit verification that project lists are filtered by the authenticated user's membership.



This was a test-coverage improvement, not a confirmed production-code bug fix.



\## Attribution note



This document describes the shared project implementation and the test improvement verified for UR09. It does not independently establish individual code authorship.

