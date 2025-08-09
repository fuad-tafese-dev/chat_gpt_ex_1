# task_manager.py

# List to store the tasks
tasks = []

def add_task(task):
    """Adds a new task to the task list."""
    tasks.append(task)
    print(f"Task '{task}' added successfully!")

def view_tasks():
    """Displays all tasks."""
    if not tasks:
        print("No tasks available.")
    else:
        print("Your tasks:")
        for i, task in enumerate(tasks, 1):
            print(f"{i}. {task}")

def remove_task(task_number):
    """Removes a task by its number in the list."""
    if 0 < task_number <= len(tasks):
        removed_task = tasks.pop(task_number - 1)
        print(f"Task '{removed_task}' removed successfully!")
    else:
        print("Invalid task number.")
