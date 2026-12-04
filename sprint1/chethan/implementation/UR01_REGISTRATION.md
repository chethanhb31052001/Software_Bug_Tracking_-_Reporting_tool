

# UR01 — Account Registration Implementation



**User story:** UR01 — Register an account  

**Endpoint:** `POST /users`  

**Source file inspected:** Shared project `main.py`  

**Verification date:** 4 December 2026



## Implementation overview



The account registration endpoint accepts user details through a JSON request.



The implementation:



1. Checks that the request contains a valid JSON object.

2. Validates that the name, email and password are text values.

3. Removes surrounding whitespace from the name and email.

4. Converts the email address to lowercase.

5. Checks that the name is not empty, the email contains `@`, and the password contains at least eight characters.

6. Hashes the password using `hash_password()` before storing it.

7. Inserts the new account into the users table.

8. Returns HTTP 201 when registration succeeds.

9. Returns HTTP 409 if the email address is already registered.

10. Returns HTTP 400 when input validation fails.



## Database handling



The implementation uses a parameterised SQL INSERT statement to store the user's name, email and password hash.



The database connection is closed in a `finally` block.



## Verification



Relevant tests were identified in the shared `test_main.py`:



- `test_member_can_view_project_and_project_list`

- `test_duplicate_email_is_rejected`

- `test_user_registration_rejects_invalid_input`

- `test_registration_and_login_reject_invalid_inputs`



The full project test suite passed with 50 tests and no failures or errors on 4 December 2026.



## Attribution note



This document describes the shared project implementation inspected for UR01. It does not independently establish individual code authorship.



