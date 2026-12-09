"""UR22 and UR18: Individual bug report editing implementation."""

from datetime import datetime, timezone

from sprint1.kalyan.implementation.bug_reporting import (
    PRIORITIES,
    is_project_member,
    validate_severity
)

EDITABLE_FIELDS = (
    "title",
    "description",
    "reproduction_steps",
    "expected_result",
    "actual_result",
    "environment",
    "severity",
    "priority"
)


def edit_bug(connection, project_id, bug_id, user_id, data):
    """
    UR22: update the editable fields of a bug report.

    Only supported fields can be changed. Severity (UR18) and
    priority must remain supported values.
    Returns a response dictionary and HTTP status code.
    """

    if not isinstance(data, dict):
        return {"error": "Send a JSON object."}, 400

    updates = {
        field: data[field] for field in EDITABLE_FIELDS if field in data
    }

    if not updates:
        return {"error": "Provide at least one field to update."}, 400

    for field, value in updates.items():
        if not isinstance(value, str):
            return {"error": field + " must be text."}, 400

        updates[field] = value.strip()

    if "title" in updates and not updates["title"]:
        return {"error": "Title cannot be empty."}, 400

    if "description" in updates and not updates["description"]:
        return {"error": "Description cannot be empty."}, 400

    if "severity" in updates and not validate_severity(updates["severity"]):
        return {"error": "Invalid severity."}, 400

    if "priority" in updates and updates["priority"] not in PRIORITIES:
        return {"error": "Invalid priority."}, 400

    if not is_project_member(connection, project_id, user_id):
        return {"error": "You are not a member of this project."}, 403

    bug = connection.execute(
        "SELECT id FROM bugs WHERE id = ? AND project_id = ?",
        (bug_id, project_id)
    ).fetchone()

    if bug is None:
        return {"error": "Bug not found in this project."}, 404

    assignments = ", ".join(field + " = ?" for field in updates)
    values = list(updates.values())
    values.append(datetime.now(timezone.utc).isoformat())
    values.extend([bug_id, project_id])

    connection.execute(
        "UPDATE bugs SET " + assignments +
        ", updated_at = ? WHERE id = ? AND project_id = ?",
        values
    )
    connection.commit()

    return {
        "message": "Bug report updated.",
        "id": bug_id,
        "updated_fields": updates
    }, 200
