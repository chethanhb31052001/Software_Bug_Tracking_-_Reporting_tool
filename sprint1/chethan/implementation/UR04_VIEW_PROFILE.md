

\# UR04 — View My Profile Implementation



\*\*User story:\*\* UR04 — View my profile  

\*\*Endpoint:\*\* `GET /users/me`  

\*\*Source file inspected:\*\* Shared project `main.py`  

\*\*Verification date:\*\* 4 December 2026



\## Implementation overview



The endpoint retrieves the profile belonging to the currently authenticated user.



The implementation:



1\. Reads the Authorization header.

2\. Requires a Bearer token.

3\. Hashes the supplied token using SHA-256.

4\. Looks up the token hash in the authentication sessions table.

5\. Rejects invalid or expired sessions.

6\. Retrieves the user record associated with the authenticated session.

7\. Returns the profile details as JSON with HTTP 200.



If authentication is missing, invalid or expired, the endpoint returns HTTP 401. If the account cannot be found, it returns HTTP 404.



\## Verification



Relevant tests identified in the shared `test\_main.py`:



\- `test\_user\_can\_view\_and\_update\_own\_profile`

\- `test\_protected\_routes\_reject\_requests\_without\_login`

\- `test\_protected\_routes\_reject\_invalid\_bearer\_token`

\- `test\_protected\_routes\_reject\_expired\_token`



The full project test suite passed with 50 tests and no failures or errors on 4 December 2026.



\## Attribution note



This document describes the shared project implementation inspected for UR04. It does not independently establish individual code authorship.



