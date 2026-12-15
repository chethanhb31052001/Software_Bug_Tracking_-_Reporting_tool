
def is_project_member(connection, project_id, user_id):
    """
    Check whether a user belongs to a project.

    Individual Sprint 3 implementation by Chethan.
    Returns True when the user is a project member,
    otherwise returns False.
    """

    member = connection.execute(
        """
        SELECT 1
        FROM project_members
        WHERE project_id = ? AND user_id = ?
        """,
        (project_id, user_id)
    ).fetchone()

    return member is not None


def check_project_membership(connection, project_id, user_id):
    """
    Check whether a user is allowed to access project data.

    Individual Sprint 3 implementation by Chethan.
    Returns 404 when the project does not exist,
    403 when the user is not a member,
    and 200 when membership is confirmed.
    """

    project = connection.execute(
        """
        SELECT 1
        FROM projects
        WHERE id = ?
        """,
        (project_id,)
    ).fetchone()

    if project is None:
        return {"error": "Project not found."}, 404

    if not is_project_member(connection, project_id, user_id):
        return {
            "error": "You are not a member of this project."
        }, 403

    return {
        "message": "Project access granted."
    }, 200
