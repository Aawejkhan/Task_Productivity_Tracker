import json
import os

FILE_NAME = "tasks.json"


def save_tasks(tasks):
    try:
        with open(FILE_NAME, "w") as file:
            json.dump(tasks, file, indent=4)

        print("Tasks saved successfully!")

    except OSError:
        print("Error: Unable to save tasks.")


def load_tasks():
    if not os.path.exists(FILE_NAME):
        return []

    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)

    except (OSError, json.JSONDecodeError):
        print("Error: Unable to load tasks.")
        return []