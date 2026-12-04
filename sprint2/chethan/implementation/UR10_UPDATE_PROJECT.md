\# UR10 — Update a Project Implementation



\*\*User story:\*\* UR10 — Update a project  

\*\*Endpoint:\*\* `PATCH /projects/<project\_id>`  

\*\*Source file inspected:\*\* Shared project `main.py`  

\*\*Verification date:\*\* 4 December 2026



\## Implementation overview



The application allows an authenticated project creator to update project information.



The implementation:



1\. Accepts project update requests through the PATCH endpoint.

2\. Validates the submitted JSON data.

3\. Checks that the user has a valid authenticated session.

4\. Identifies the project being updated.

5\. Checks that the authenticated user is the project creator.

6\. Updates the permitted project details.

7\. Commits the changes to the database.

8\. Returns the updated project information with HTTP 200.

9\. Rejects invalid input and duplicate project names.



\## Testing and verification



Relevant test:



`test\_creator\_can\_update\_project\_name\_and\_description`



The test verifies that the project creator can update the project name and description successfully.



\*\*Result:\*\* Passed individually.



The full shared project test suite also passed with 50 tests, 0 failures and 0 errors.



\## Attribution note



This document describes the shared project implementation inspected for UR10 and records the test verification. It does not independently establish individual code authorship.

