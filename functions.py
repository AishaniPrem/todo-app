FILEPATH = "files/todos.txt"

def get_tasks(filepath=FILEPATH):
    """Read tasks from a file and return a list of tasks."""
    with open(filepath, "r") as file:
        tasks = file.readlines()
    return tasks

def write_tasks(tasks, filepath=FILEPATH):
    """Write a list of tasks to a file."""
    with open(filepath, "w") as file:
        file.writelines(tasks)

if __name__ == "__main__":
    print("This module provides functions to read and write tasks to a file.")