from task_manager.validation import (
    validate_task_title,
    validate_task_description,
    validate_due_date,
)

# The shelf where all our tasks live
tasks = []


def add_task(title, description, due_date):
    # Ask the validators first. If any says no, stop.
    if not validate_task_title(title):
        return
    if not validate_task_description(description):
        return
    if not validate_due_date(due_date):
        return

    task = {
        "title": title.strip(),
        "description": description.strip(),
        "due_date": due_date,
        "completed": False,
    }
    tasks.append(task)
    print("Task added successfully!")


def mark_task_as_complete(index, tasks=tasks):
    # index 0 means the first task
    if 0 <= index < len(tasks):
        tasks[index]["completed"] = True
        print("Task marked as complete!")
    else:
        print("Error: No task with that number.")


def view_pending_tasks(tasks=tasks):
    pending = [t for t in tasks if not t["completed"]]
    if not pending:
        print("No pending tasks.")
    for number, task in enumerate(tasks, start=1):
        if not task["completed"]:
            print(f"{number}. {task['title']} - {task['description']} (due {task['due_date']})")
    return pending


def calculate_progress(tasks=tasks):
    if len(tasks) == 0:
        return 0
    done = len([t for t in tasks if t["completed"]])
    progress = done / len(tasks) * 100
    return progress