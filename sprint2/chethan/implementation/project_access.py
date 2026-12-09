def get_user_projects(connection, user_id):
    """
    Retrieve projects associated with a specific user.

    Only projects linked through the project_members table
    are returned, ordered by project ID.
    """
    projects = connection.execute(
        """
        SELECT projects.id, projects.name, projects.description,
               projects.created_by, projects.created_at
        FROM projects
        JOIN project_members
          ON project_members.project_id = projects.id
        WHERE project_members.user_id = ?
        ORDER BY projects.id
        """,
        (user_id,)
    ).fetchall()

    return [dict(project) for project in projects]