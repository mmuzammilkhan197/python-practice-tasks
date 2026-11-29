student_list = {}


def add_student(name, semester):
    if name in student_list:
        print(f"{name} already exists")
    else:
        student_list[name] = semester
        print(f"Added {name} with semester {semester}")


def update_student(name, semester):
    if name in student_list:
        student_list[name] = semester
        print(f"{name} updated to semester {semester}")
    else:
        print(f"{name} not found")


def delete_student(name):
    if name in student_list:
        del student_list[name]
        print(f"{name} successfully deleted")
    else:
        print(f"{name} not found")


def view_all_student():
    if student_list:
        for name, semester in student_list.items():
            print(f"{name} : {semester}")
    else:
        print("Student Not Found")


def main():
    while True:
        print("\nStudent Management System")
        print("1. Add Student")
        print("2. Update Student")
        print("3. Delete Student")
        print("4. View All Students")
        print("5. Exit")

        choice = int(input("Enter the choice: "))

        if choice == 1:
            name = input("Enter student name: ")
            semester = int(input("Enter student semester: "))
            add_student(name, semester)

        elif choice == 2:
            name = input("Enter student name: ")
            semester = int(input("Enter student semester: "))
            update_student(name, semester)

        elif choice == 3:
            name = input("Enter student name: ")
            delete_student(name)

        elif choice == 4:
            view_all_student()

        elif choice == 5:
            print("This program is closing...")
            break

        else:
            print("Invalid Choice...")


main()
