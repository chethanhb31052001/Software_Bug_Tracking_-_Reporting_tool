import sqlite3


def update_project(connection, project_id, user_id, data):
    """
    Update a project's name or description.

    Only the project creator is permitted to make changes.
    Returns a response dictionary and HTTP status code.
    """

    if not isinstance(data, dict):
        return {"error": "Send a JSON object."}, 400

    updates = {}

    if "name" in data:
        if not isinstance(data["name"], str) or not data["name"].strip():
            return {"error": "Project name cannot be empty."}, 400

        updates["name"] = data["name"].strip()

    if "description" in data:
        if not isinstance(data["description"], str):
            return {"error": "Project description must be text."}, 400

        updates["description"] = data["description"].strip()

    if not updates:
        return {
            "error": "Provide a name or description to update."
        }, 400

    project = connection.execute(
        "SELECT created_by FROM projects WHERE id = ?",
        (project_id,)
    ).fetchone()

    if project is None:
        return {"error": "Project not found."}, 404

    if project["created_by"] != user_id:
        return {
            "error": "Only the project creator can edit the project."
        }, 403

    assignments = ", ".join(
        field + " = ?" for field in updates
    )

    values = list(updates.values()) + [project_id]

    try:
        connection.execute(
            "UPDATE projects SET " + assignments + " WHERE id = ?",
            values
        )
        connection.commit()

    except sqlite3.IntegrityError:
        connection.rollback()
        return {
            "error": "A project with that name already exists."
        }, 409

    return {
        "message": "Project updated.",
        "id": project_id,
        "updated_fields": updates
    }, 200