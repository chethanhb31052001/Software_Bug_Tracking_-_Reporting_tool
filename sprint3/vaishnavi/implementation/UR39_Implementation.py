import sqlite3

connection = sqlite3.connect(":memory:")
connection.execute("PRAGMA foreign_keys = ON")

connection.executescript("""
    CREATE TABLE projects (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL
    );

    CREATE TABLE bugs (
        id INTEGER PRIMARY KEY,
        project_id INTEGER NOT NULL,
        title TEXT NOT NULL,
        FOREIGN KEY (project_id) REFERENCES projects(id)
    );

    CREATE TABLE comments (
        id INTEGER PRIMARY KEY,
        bug_id INTEGER NOT NULL,
        content TEXT NOT NULL,
        FOREIGN KEY (bug_id) REFERENCES bugs(id)
    );
""")


def create_project(project_id, name):
    connection.execute(
        "INSERT INTO projects VALUES (?, ?)",
        (project_id, name)
    )
    connection.commit()


def create_bug(bug_id, project_id, title):
    connection.execute(
        "INSERT INTO bugs VALUES (?, ?, ?)",
        (bug_id, project_id, title)
    )
    connection.commit()


def list_project_bugs(project_id):
    return connection.execute(
        """
        SELECT id, title FROM bugs
        WHERE project_id = ?
        ORDER BY id
        """,
        (project_id,)
    ).fetchall()


def get_bug(project_id, bug_id):
    bug = connection.execute(
        """
        SELECT id, title FROM bugs
        WHERE project_id = ? AND id = ?
        """,
        (project_id, bug_id)
    ).fetchone()

    if bug is None:
        return 404, "Bug not found in this project"

    return 200, bug


def update_bug(project_id, bug_id, title):
    cursor = connection.execute(
        """
        UPDATE bugs SET title = ?
        WHERE project_id = ? AND id = ?
        """,
        (title, project_id, bug_id)
    )

    connection.commit()

    if cursor.rowcount == 0:
        return 404, "Bug not found in this project"

    return 200, "Bug updated successfully"


def add_comment(project_id, bug_id, content):
    status, result = get_bug(project_id, bug_id)

    if status != 200:
        return status, result

    connection.execute(
        "INSERT INTO comments (bug_id, content) VALUES (?, ?)",
        (bug_id, content)
    )
    connection.commit()

    return 201, "Comment added successfully"


def list_comments(project_id, bug_id):
    status, result = get_bug(project_id, bug_id)

    if status != 200:
        return status, result

    comments = connection.execute(
        "SELECT content FROM comments WHERE bug_id = ?",
        (bug_id,)
    ).fetchall()

    return 200, comments


if __name__ == "__main__":

    create_project(1, "Project A")
    create_project(2, "Project B")

    create_bug(1, 1, "Login error")
    create_bug(2, 2, "Payment error")

    print("UR39 - Project Data Isolation Testing")

    print("Project A bugs:", list_project_bugs(1))
    print("Project B bugs:", list_project_bugs(2))

    print("Correct project:", get_bug(1, 1))

    print("Cross-project access:", get_bug(1, 2))

    print("Cross-project update:",
          update_bug(1, 2, "Changed title"))

    print("Add comment:",
          add_comment(1, 1, "Bug confirmed"))

    print("Correct project comments:",
          list_comments(1, 1))

    print("Cross-project comments:",
          list_comments(2, 1))

    print("Project B unchanged:",
          list_project_bugs(2))

    connection.close()
