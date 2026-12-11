from datetime import datetime

# Import validation functions
from task_manager.validation import validate_task_title, validate_task_description, validate_due_date

# Define tasks list
tasks = []

# Implement add_task function
def add_task(title, description, due_date):
        validate_task_title(title)
        validate_task_description(description)
        validate_due_date(due_date)
  
        task = {
        "title": title,
        "description": description,
        "due_date": due_date,
        "completed": False
    }
        tasks.append(task)
        print("Task added successfully!")
    
# Implement mark_task_as_complete function
def mark_task_as_complete(index, tasks=tasks):
    if 0 <= index < len(tasks):
        tasks[index]["completed"] = True
    else:
        print("Invalid task number. ")
        return
    print("Task marked as complete!")
    
# Implement view_pending_tasks function
def view_pending_tasks(tasks=tasks):
    pending = [task for task in tasks if not task["completed"]]
    if not pending:
        print("No pending tasks.")
        return
    for i, task in enumerate(tasks):
        if not task["completed"]:
            print(f"{i + 1}. {task['title']} - due {task['due_date']}")
    

# Implement calculate_progress function
def calculate_progress(tasks=tasks):
    if len(tasks) == 0:
        return 0
    done = sum(1 for task in tasks if task["completed"])
    progress = done / len(tasks) * 100
    return progress