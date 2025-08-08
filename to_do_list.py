import json

#function to load tasks
def load_tasks():
    try:
        with open ( "tasks.json","r") as file:
            data = json.load(file)
            return data
    except FileNotFoundError:
        return []

#function to save tasks
def save_tasks(tasks):
    with open("tasks.json", "w") as file:
        json.dump(tasks, file)

#function to add tasks
def add_task(tasks, task_description):
    tasks= {"description": task_description, "completed":False}
    tasks.append(tasks)
    print("Task added yayy")

#function to view task
def view_task(tasks):
    if not tasks:
        print("no taks available")
    else:
        for i,task in enumerate(tasks):
            status = "✓" if task["completed"] else "✗"
            print(f"{i+1}. {task['description']}")

#function to delete task
def delete_task(tasks, index):
    if 0 <= index < len(tasks):
        removed = tasks.pop(index)
        save_tasks(tasks)
        print(f" Removed task: {removed['description']}")
    else:
        print("❌ Invalid task number.")

#function to show completed task
def complete_task(tasks, index):
    if 0 <= index < len(tasks):
        tasks[index]["completed"] = True
        save_tasks(tasks)
        print(" Task marked as completed!")
    else:
        print(" Invalid task number.")

#function for main menu
def main_menu():
    tasks = load_tasks()

    while True:
        print("\n--- TO-DO LIST MENU ---")
        print("1. View Tasks")
        print("2. Add Task")
        print("3. Delete Task")
        print("4. Complete Task")
        print("5. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            view_tasks(tasks)
        elif choice == "2":
            desc = input("Enter task description: ")
            add_task(tasks, desc)
        elif choice == "3":
            view_tasks(tasks)
            try:
                idx = int(input("Enter task number to delete: ")) - 1
                delete_task(tasks, idx)
            except ValueError:
                print("Invalid input.")
        elif choice == "4":
            view_tasks(tasks)
            try:
                idx = int(input("Enter task number to mark complete: ")) - 1
                complete_task(tasks, idx)
            except ValueError:
                print("Invalid input.")
        elif choice == "5":
            print(" Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

#running main
main_menu()