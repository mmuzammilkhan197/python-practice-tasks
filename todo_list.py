todo_list = []


# Function to display menu
def show_menu():
    print("\n" + "=" * 35)
    print("          TODO LIST MANAGER")
    print("=" * 35)
    print("1. Add New Task")
    print("2. Remove Task")
    print("3. Update Task")
    print("4. View All Tasks")
    print("5. Exit")
    print("=" * 35)


# Function to add a task
def add_task():
    task = input("Enter your new task: ").strip()

    if not task:
        print("\nError: Task cannot be empty.")
    elif task in todo_list:
        print("\nThis task already exists in your list.")
    else:
        todo_list.append(task)
        print(f"\nSuccess! '{task}' has been added to your todo list.")


# Function to remove a task
def remove_task():
    if not todo_list:
        print("\nYour todo list is empty. There is no task to remove.")
        return

    print("\n--- Remove Task ---")
    view_tasks()

    task = input("\nEnter the task you want to remove: ").strip()

    if task in todo_list:
        todo_list.remove(task)
        print(f"\nSuccess! '{task}' has been removed from your todo list.")
    else:
        print("\nError: The task you entered was not found.")


# Function to update a task
def update_task():
    if not todo_list:
        print("\nYour todo list is empty. There is no task to update.")
        return

    print("\n--- Update Task ---")
    view_tasks()

    old_task = input("\nEnter the existing task: ").strip()

    if old_task in todo_list:
        new_task = input("Enter the new task: ").strip()

        if not new_task:
            print("\nError: New task cannot be empty.")
        elif new_task in todo_list:
            print("\nThis task already exists in your todo list.")
        else:
            index = todo_list.index(old_task)
            todo_list[index] = new_task

            print(f"\nSuccess! '{old_task}' has been updated to '{new_task}'.")
    else:
        print("\nError: The task you entered was not found.")


# Function to view all tasks
def view_tasks():
    print("\n" + "-" * 35)
    print("           YOUR TODO TASKS")
    print("-" * 35)

    if not todo_list:
        print("Your todo list is currently empty.")
    else:
        for index, task in enumerate(todo_list, start=1):
            print(f"{index}. {task}")

        print("-" * 35)
        print(f"Total Tasks: {len(todo_list)}")

    print("-" * 35)


# Main program
while True:
    show_menu()

    try:
        choice = int(input("Enter your choice (1-5): "))

        match choice:
            case 1:
                add_task()

            case 2:
                remove_task()

            case 3:
                update_task()

            case 4:
                view_tasks()

            case 5:
                print("\nThank you for using Todo List Manager!")
                print("Goodbye! Have a productive day.")
                break

            case _:
                print("\nInvalid choice! Please select a number from 1 to 5.")

    except ValueError:
        print("\nInvalid input! Please enter a valid number.")
