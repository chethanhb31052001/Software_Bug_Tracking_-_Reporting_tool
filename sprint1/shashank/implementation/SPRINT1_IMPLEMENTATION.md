# Sprint 1 implementation — Shashank

This folder contains executable Python code for the three stories assigned to Shashank in the requirements allocation.

| Story | Implemented behaviour | Acceptance checks |
|---|---|---|
| UR02 — Sign in | Email normalisation, PBKDF2-HMAC-SHA256 password verification, constant-time hash comparison, random bearer token and token expiry. | Valid credentials issue a token; invalid credentials and malformed email are rejected. |
| UR08 — View a project | Authenticated retrieval of project details with membership enforcement. | A member can retrieve details; a non-member, unknown project or invalid token is rejected. |
| UR11 — Add a project member | Creator/Project Manager adds an existing user; unknown users and duplicate memberships are rejected. | Existing non-member can be added; unknown user, duplicate member and non-creator are rejected. |

## Run
From the repository root:

```powershell
python -m unittest discover -s sprint1/shashank/tests -p "test_*.py" -v
```

## Scope and integration note
`project_access.py` is a standard-library, in-memory reference implementation scoped to these assigned stories. It is not a replacement for the shared application's API, database, registration or logout implementation. Before claiming integrated completion, adapt its service operations to the team's agreed persistence and authentication interfaces and run integration tests.
