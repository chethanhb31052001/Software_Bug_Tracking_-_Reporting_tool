def validate_bug_input(data):

    if not isinstance(data, dict):
        return 400, "Invalid JSON object"

    title = data.get("title", "")
    description = data.get("description", "")

    if not isinstance(title, str):
        return 400, "Title must be text"

    if not isinstance(description, str):
        return 400, "Description must be text"

    if not title.strip():
        return 400, "Title is required"

    if not description.strip():
        return 400, "Description is required"

    severity = data.get("severity", "medium")
    priority = data.get("priority", "normal")

    valid_severities = [
        "low", "medium", "high", "critical"
    ]

    valid_priorities = [
        "low", "normal", "high", "urgent"
    ]

    if severity not in valid_severities:
        return 400, "Invalid severity"

    if priority not in valid_priorities:
        return 400, "Invalid priority"

    environment = data.get("environment", "")

    if not isinstance(environment, str):
        return 400, "Environment must be text"

    return 200, "Input validation successful"


if __name__ == "__main__":

    print("UR38 - API Input Validation Testing")

    valid_bug = {
        "title": "Login error",
        "description": "Unable to login",
        "severity": "high",
        "priority": "urgent",
        "environment": "Windows 11"
    }

    print("Valid input:",
          validate_bug_input(valid_bug))

    print("Invalid JSON:",
          validate_bug_input("Invalid data"))

    print("Missing title:",
          validate_bug_input({
              "description": "Login error"
          }))

    print("Invalid data type:",
          validate_bug_input({
              "title": 123,
              "description": "Login error"
          }))

    print("Invalid severity:",
          validate_bug_input({
              **valid_bug,
              "severity": "unknown"
          }))

    print("Invalid priority:",
          validate_bug_input({
              **valid_bug,
              "priority": "unknown"
          }))

    print("Invalid environment:",
          validate_bug_input({
              **valid_bug,
              "environment": 123
          }))
