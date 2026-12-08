import matplotlib.pyplot as plt

def show_analysis(tasks):
    total_tasks = len(tasks)
    completed = 0
    pending = 0

    for task in tasks:
        if task["status"] == "Completed":
            completed += 1
        else:
            pending += 1

    print("\n===== TASK ANALYSIS =====")
    print("Total Tasks:", total_tasks)
    print("Completed Tasks:", completed)
    print("Pending Tasks:", pending)

    if total_tasks > 0:
        percentage = (completed / total_tasks) * 100
        print("Completion Percentage:", round(percentage, 2), "%")
    else:
        print("No tasks available for analysis.")

    # Task status chart
    labels = ["Completed", "Pending"]
    values = [completed, pending]

    plt.bar(labels, values)
    plt.title("Task Productivity Analysis")
    plt.xlabel("Task Status")
    plt.ylabel("Number of Tasks")
    plt.show()