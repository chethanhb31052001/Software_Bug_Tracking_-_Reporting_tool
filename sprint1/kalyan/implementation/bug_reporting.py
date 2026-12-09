"""UR14 and UR18: Individual bug report submission implementation."""

SEVERITIES = ("low", "medium", "high", "critical")
PRIORITIES = ("low", "normal", "high", "urgent")
OPTIONAL_TEXT_FIELDS = (
    "reproduction_steps",
    "expected_result",
    "actual_result",
    "environment"
)


def is_project_member(connection, project_id, user_id):
    """Return True when the user belongs to the project."""

    member = connection.execute(
        """
        SELECT 1 FROM project_members
        WHERE project_id = ? AND user_id = ?
        """,
        (project_id, user_id)
    ).fetchone()

    return member is not None


def validate_severity(severity):
    """UR18: return True only for a supported severity value."""

    return severity in SEVERITIES


def create_bug(connection, project_id, user_id, data):
    """
    Submit a bug report to a project.

    Only project members may submit a bug report.
    Returns a response dictionary and HTTP status code.
    """

    if not isinstance(data, dict):
        return {"error": "Send a JSON object."}, 400

    title = data.get("title", "")
    description = data.get("description", "")

    if not isinstance(title, str) or not isinstance(description, str):
        return {"error": "Title and description must be text."}, 400

    title = title.strip()
    description = description.strip()

    if not title or not description:
        return {"error": "Title and description are required."}, 400

    severity = data.get("severity", "medium")
    priority = data.get("priority", "normal")

    if not validate_severity(severity):
        return {"error": "Invalid severity."}, 400

    if priority not in PRIORITIES:
        return {"error": "Invalid priority."}, 400

    optional_fields = {}

    for field in OPTIONAL_TEXT_FIELDS:
        value = data.get(field, "")

        if not isinstance(value, str):
            return {"error": field + " must be text."}, 400

        optional_fields[field] = value.strip()

    if not is_project_member(connection, project_id, user_id):
        return {"error": "You are not a member of this project."}, 403

    cursor = connection.execute(
        """
        INSERT INTO bugs (
            project_id, reporter_id, title, description,
            reproduction_steps, expected_result, actual_result,
            environment, severity, priority
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (
            project_id,
            user_id,
            title,
            description,
            optional_fields["reproduction_steps"],
            optional_fields["expected_result"],
            optional_fields["actual_result"],
            optional_fields["environment"],
            severity,
            priority
        )
    )
    connection.commit()

    return {
        "id": cursor.lastrowid,
        "project_id": project_id,
        "reporter_id": user_id,
        "title": title,
        "description": description,
        "severity": severity,
        "priority": priority,
        "status": "new"
    }, 201
