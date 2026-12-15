
def remove_project_member(connection, project_id, requester_id, user_id):
    """
    Remove a project member.

    Individual Sprint 3 implementation by Chethan.
    Only the project creator can remove an eligible member.
    The creator cannot remove themselves, and members with
    open assigned bugs cannot be removed.
    Returns a response dictionary and HTTP status code.
    """

    project = connection.execute(
        "SELECT created_by FROM projects WHERE id = ?",
        (project_id,)
    ).fetchone()

    if project is None:
        return {"error": "Project not found."}, 404

    if project["created_by"] != requester_id:
        return {
            "error": "Only the project creator can remove members."
        }, 403

    if user_id == project["created_by"]:
        return {
            "error": "The project creator cannot be removed."
        }, 400

    member = connection.execute(
        """
        SELECT 1 FROM project_members
        WHERE project_id = ? AND user_id = ?
        """,
        (project_id, user_id)
    ).fetchone()

    if member is None:
        return {
            "error": "That user is not a project member."
        }, 404

    open_bugs = connection.execute(
        """
        SELECT COUNT(*) AS count FROM bugs
        WHERE project_id = ?
          AND assignee_id = ?
          AND status NOT IN ('resolved', 'closed')
        """,
        (project_id, user_id)
    ).fetchone()["count"]

    if open_bugs:
        return {
            "error": "Reassign this member's open bugs before removing them.",
            "open_assigned_bugs": open_bugs
        }, 409

    connection.execute(
        """
        DELETE FROM project_members
        WHERE project_id = ? AND user_id = ?
        """,
        (project_id, user_id)
    )
    connection.commit()

    return {
        "message": "Project member removed.",
        "project_id": project_id,
        "user_id": user_id
    }, 200
