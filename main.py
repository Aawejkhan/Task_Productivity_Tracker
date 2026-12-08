from task_manager import (
    add_task,
    view_tasks,
    update_task,
    delete_task
)

from storage import save_tasks, load_tasks
from analysis import show_analysis


def main():
    tasks = load_tasks()

    while True:
        print("\n===== TASK PRODUCTIVITY TRACKER =====")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Task Analysis")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_task(tasks)
            save_tasks(tasks)

        elif choice == "2":
            view_tasks(tasks)

        elif choice == "3":
            update_task(tasks)
            save_tasks(tasks)

        elif choice == "4":
            delete_task(tasks)
            save_tasks(tasks)

        elif choice == "5":
            show_analysis(tasks)

        elif choice == "6":
            print("Thank you for using the application!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()