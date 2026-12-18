# UR40 — Administer User Accounts

## Requirement
As an Administrator, manage user accounts and roles. Only an authorised administrator may perform account or role-management actions, and changes must be persisted.

## API
- `GET /admin/users` — list account details.
- `POST /admin/users` — create an account with a supported role.
- `PATCH /admin/users/<user_id>` — update name, email, role, or active state.

Supported roles are `reporter`, `developer`, `project_manager`, and `administrator`. Public registration continues to assign the default `reporter` role; it does not accept a role from the request.

## Security controls
- Every admin endpoint requires a valid, unexpired bearer token and the `administrator` role.
- Account passwords are stored using the application's PBKDF2-SHA256 password hashing.
- Deactivation is persisted using `is_active = 0`; deactivated accounts cannot log in and their existing tokens are revoked.
- The last active administrator cannot be demoted or deactivated, and an administrator cannot deactivate or demote their own account.
- The first administrator is bootstrapped out-of-band: create the account through normal registration, set `BOOTSTRAP_ADMIN_EMAIL` to that account's email, then start the application (or run database initialisation). Never expose administrator role assignment through public registration.

## Acceptance evidence
Automated tests cover unauthorised access, admin account creation, role updates, account deactivation, blocked login after deactivation, invalid roles, and protection of the last active administrator. See `sprint3/shashank/tests/test_sprint3_shashank.py`.
