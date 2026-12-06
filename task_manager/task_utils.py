from datetime import datetime

# Import validation functions
from task_manager.validation import (
    validate_task_title,
    validate_task_description,
    validate_due_date,
)

# Define tasks list
tasks = []

# Implement add_task function
def add_task(title, description, due_date):
    validate_task_title(title)
    validate_task_description(description)
    validate_due_date(due_date)
    tasks.append({
        "title": title,
        "description": description,
        "due_date": due_date,
        "completed": False,
    })
    print("Task added successfully!")

# Implement mark_task_as_complete function
def mark_task_as_complete(index, tasks=tasks):
    if index < 0 or index >= len(tasks):
        print("Invalid task number.")
        return
    tasks[index]["completed"] = True
    print("Task marked as complete!")

# Implement view_pending_tasks function
def view_pending_tasks(tasks=tasks):
    pending = [(number, task) for number, task in enumerate(tasks, start=1)
               if not task["completed"]]
    if len(pending) == 0:
        print("No pending tasks.")
        return
    for number, task in pending:
        print(f"{number}. {task['title']} - {task['description']} (Due: {task['due_date']})")

# Implement calculate_progress function
def calculate_progress(tasks=tasks):
    if len(tasks) == 0:
        progress = 0
    else:
        completed = sum(1 for task in tasks if task["completed"])
        progress = completed / len(tasks) * 100
    return progress
