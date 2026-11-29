student_list = {}


def add_student(name, department):
    if name in student_list:
        print(f"{name} already exists")
    else:
        student_list[name] = department
        print(f"Added {name} with department {department}")


def update_student(name, department):
    if name in student_list:
        student_list[name] = department
        print(f"{name} updated to department {department}")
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
        for name, department in student_list.items():
            print(f"{name} : {department}")
    else:
        print("Student Not Found")


def search_student(name):
    if name in student_list:
        print("Student Found!")
        print("Name:", name)
        print("Department:", student_list[name])
    else:
        print("Student Not Found")


def count_students():
    print("Total Students:", len(student_list))



def main():
    while True:
        print("\n===== Student Management System =====")
        print("1. Add Student")
        print("2. Update Student")
        print("3. Delete Student")
        print("4. View All Students")
        print("5. Search Student")
        print("6. Exit")
        print("7. Count Total Students")

        choice = int(input("Enter your choice: "))

        if choice == 1:
            name = input("Enter student name: ")
            department = input("Enter student department: ")
            add_student(name, department)

        elif choice == 2:
            name = input("Enter student name: ")
            department = input("Enter new department: ")
            update_student(name, department)

        elif choice == 3:
            name = input("Enter student name: ")
            delete_student(name)

        elif choice == 4:
            view_all_student()

        elif choice == 5:
            name = input("Enter student name: ")
            search_student(name)

        elif choice == 6:
            print("This program is closing...")
            break

        elif choice == 7:
            count_students()

        else:
            print("Invalid Choice...")


main()
