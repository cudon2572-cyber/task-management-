from datetime import datetime


def validate_task_title(title):
    if not title or len(title.strip()) == 0:
        raise ValueError("Task title cannot be empty.")
    return True


def validate_task_description(description):
    if not description or len(description.strip()) == 0:
        raise ValueError("Task description cannot be empty.")
    return True


def validate_due_date(due_date):
    if not due_date or len(due_date.strip()) == 0:
        raise ValueError("Invalid due date format. Please use YYYY-MM-DD.")
    try:
        datetime.strptime(due_date, "%Y-%m-%d")
        return True
    except ValueError:
        raise ValueError("Invalid due date format. Please use YYYY-MM-DD.")