todo_list = []


def add_task():
    add = input("Enter task to add: ").strip()

    if add in todo_list:
        print("This task already exists!")

    else:
        todo_list.append(add)
        print("Task added successfully!")


def remove_task():
    if not todo_list:
        print("Todo list is empty!")
        return
    remove = input("Enter task name to remove: ").strip()

    if remove in todo_list:
        todo_list.remove(remove)
        print("Task removed successfully!")
    else:
        print("Task not found! Please enter a valid task.")


def update_task():
    if not todo_list:
        print("Todo list is empty!")
        return

    update = input("Enter task name to update: ").strip()

    if update not in todo_list:
        print("Task not found!")
        return

    index = todo_list.index(update)

    new_task = input("Enter new task name: ").strip()

    if new_task in todo_list and new_task != update:
        print("This task already exists!")

    else:
        todo_list[index] = new_task
        print("Task updated successfully!")


def view_tasks():
    if not todo_list:
        print("Todo list is empty!")

    else:
        print("\n========== TODO LIST ==========")

        for index, task in enumerate(todo_list, start=1):
            print(f"{index}. {task}")

        print("="*30)


def main():
    while True:
        print("\n========== Welcome to TODO LIST ==========")
        print("1. Add")
        print("2. Remove")
        print("3. Update")
        print("4. View")
        print("5. Exit")
        print("="*30)

        choice = input("Choose any number: ")
        if choice == "1":
            add_task()
        elif choice == "2":
            remove_task()
        elif choice == "3":
            update_task()
        elif choice == "4":
            view_tasks()
        elif choice == "5":
            print("Thank you for visiting this program.")
            break
        else:
            print("Invalid Choose! Please Try Again")


main()
