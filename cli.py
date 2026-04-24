from functions import get_tasks, write_tasks
import time
print("Welcome to your todo list")

print("It is " + time.strftime("%b %d, %X"))

while True:
    user_action =  input("Type add, show, edit, complete or exit ")
    user_action = user_action.lower()
    user_action = user_action.strip()

    if "add" in user_action:
        task = input ("Enter task name: ") + "\n"
        tasks = get_tasks()

        tasks.append(task)

        write_tasks(tasks)

    elif "show" in user_action:
        tasks = get_tasks()

        for index, item in enumerate(tasks):
            row=f"{index+1}-{item.strip("\n")}"
            print(row)

    elif "edit" in user_action:
        number = int(input ("Number task to edit: ")) - 1
        new_task = input("Enter new task name") + "\n"

        tasks = get_tasks()
        tasks[number] = new_task

        write_tasks(tasks)

    elif "complete" in user_action:
        tasks = get_tasks()
        number = int(input("Number task to complete: ")) - 1
        completed_task = tasks[number]
        tasks.pop(number)
        print(f"Task {completed_task.strip("\n")} is complete")
        write_tasks(tasks)

    elif "exit" in user_action:
        break
    else:
        print("Command is not valid")

print("Have a productive day!")

