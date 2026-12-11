from datetime import datetime


def validate_task_title(title):
    # A title is OK if it's not empty after removing spaces
    if not title or not title.strip():
        print("Error: Title cannot be empty.")
        return False
    return True


def validate_task_description(description):
    # Same idea: the description can't be blank
    if not description or not description.strip():
        print("Error: Description cannot be empty.")
        return False
    return True


def validate_due_date(due_date):
    # The date must look like 2026-12-31
    try:
        datetime.strptime(due_date, "%Y-%m-%d")
        return True
    except ValueError:
        print("Error: Date must be in YYYY-MM-DD format.")
        return False