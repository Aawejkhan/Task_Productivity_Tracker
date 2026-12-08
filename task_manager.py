def add_task(tasks):
    title = input("Enter task name: ")

    if title.strip() == "":
        print("Task name cannot be empty.")
        return

    task_id = max([task["id"] for task in tasks], default=0) + 1

    task = {
        "id": task_id,
        "title": title,
        "status": "Pending"
    }

    tasks.append(task)
    print("Task added successfully!")


def view_tasks(tasks):
    if not tasks:
        print("No tasks found.")
        return

    print("\n===== YOUR TASKS =====")

    for task in tasks:
        print(
            "ID:", task["id"],
            "| Name:", task["title"],
            "| Status:", task["status"]
        )


def update_task(tasks):
    view_tasks(tasks)

    if not tasks:
        return

    try:
        task_id = int(input("Enter Task ID to update: "))
    except ValueError:
        print("Please enter a valid number.")
        return

    for task in tasks:
        if task["id"] == task_id:
            new_title = input("Enter new task name: ")

            if new_title.strip() != "":
                task["title"] = new_title

            print("1. Pending")
            print("2. Completed")

            status_choice = input("Choose new status: ")

            if status_choice == "1":
                task["status"] = "Pending"
            elif status_choice == "2":
                task["status"] = "Completed"

            print("Task updated successfully!")
            return

    print("Task ID not found.")


def delete_task(tasks):
    view_tasks(tasks)

    if not tasks:
        return

    try:
        task_id = int(input("Enter Task ID to delete: "))
    except ValueError:
        print("Please enter a valid number.")
        return

    for task in tasks:
        if task["id"] == task_id:
            tasks.remove(task)
            print("Task deleted successfully!")
            return

    print("Task ID not found.")