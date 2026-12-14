def display_menu():
    print("\nTo-Do List Application")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Remove Task")
    print("4. Exit")

def view_tasks(task_list):
    if not task_list:
        print("No tasks in the list.")
    else:
        print("\nTasks: ")
        for index, task in enumerate(task_list, start=1):
            print(f"{index}. {task}")

def add_task(task_list):
    task = input("Enter the task: ")
    task_list.append(task)
    print(f"Task '{task}' added successfully.")


def remove_task(task_list):
    if not task_list:
        print("No tasks to remove.")
        return
    print("Tasks:")
    for index, task in enumerate(task_list, start=1):
        print(f"{index}. {task}")
    try:
        task_index = int(input("Enter the task number to remove: ")) - 1
        if 0 <= task_index < len(task_list):
            removed_task = task_list.pop(task_index)
            print(f"Task '{removed_task}' removed successfully.")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")   


def todo_list_app():
    task_list = []
    while True:
        display_menu()
        choice = input("Enter your choice (1-4): ")
        if choice == '1':
            add_task(task_list)
        elif choice == '2':
            view_tasks(task_list)
        elif choice == '3':
            remove_task(task_list)
        elif choice == '4':
            print("Exiting the application.")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    todo_list_app() 