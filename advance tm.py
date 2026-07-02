import json

tasks = []
with open("tasks.json","r") as file:
    task=json.load(file)




def add_task():
    while True:
        task = input("Enter a task (or type 'no' to stop): ")
        



        if task.lower() == "no":
            break

        tasks.append(task)


def remove_task():
    if not tasks:
        print("No tasks available.")
        return

    while True:
        show_tasks()

        task = input("Enter task to remove (or type 'no' to stop): ")

        if task.lower() == "no":
            break

        if task in tasks:
            tasks.remove(task)
            print("Task removed.")
        else:
            print("Task not found.")


def show_tasks():
    if not tasks:
        print("No tasks available.")
    else:
        print("\nYour Tasks:")
        for i, task in range(tasks, start=1):
            print(f"{i}. {task}")


while True:
    print("\n------ TASK MANAGER ------")
    print("1. Add Task")
    print("2. Remove Task")
    print("3. Show Tasks")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_task()

    elif choice == "2":
        remove_task()

    elif choice == "3":
        show_tasks()

    elif choice == "4":
        print("Goodbye!")
        break

    else:
        print("Invalid choice.")

with open("tasks.json","w") as file:
  json.dump(task,file)
