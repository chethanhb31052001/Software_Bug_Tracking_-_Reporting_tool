# UR17 - Include Environment Details
# Contributor: Vaishnavi Morsu
# Sprint: 2
# Standalone implementation demonstration

import sqlite3

connection = sqlite3.connect(":memory:")
connection.execute("""
    CREATE TABLE bugs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        environment TEXT
    )
""")

# Store bug environment details
def create_bug(title, environment):
    cursor = connection.execute(
        "INSERT INTO bugs (title, environment) VALUES (?, ?)",
        (title, environment)
    )
    connection.commit()
    return cursor.lastrowid


# Update environment details
def edit_bug(bug_id, environment):
    connection.execute(
        "UPDATE bugs SET environment = ? WHERE id = ?",
        (environment, bug_id)
    )
    connection.commit()


# Retrieve environment details
def get_bug(bug_id):
    return connection.execute(
        "SELECT environment FROM bugs WHERE id = ?",
        (bug_id,)
    ).fetchone()


# Test UR17 functionality
bug_id = create_bug(
    "Login page error",
    "Windows 11, Google Chrome"
)

print("UR17 - Include Environment Details")
print("Stored environment:", get_bug(bug_id)[0])

edit_bug(bug_id, "Windows 11, Microsoft Edge")

print("Updated environment:", get_bug(bug_id)[0])

assert get_bug(bug_id)[0] == "Windows 11, Microsoft Edge"

print("UR17 demonstration: PASS")

connection.close()
