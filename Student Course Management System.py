# Student Course Management System

students = {}


def add_student():
    """Add a new student to the system."""
    student_id = input("Enter Student ID: ")

    if student_id in students:
        print("Student ID already exists.\n")
        return

    name = input("Enter Student Name: ")
    course = input("Enter Course: ")

    students[student_id] = {
        "Name": name,
        "Course": course
    }

    print("Student added successfully.\n")


def display_students():
    """Display all enrolled students."""
    if not students:
        print("No students enrolled.\n")
        return

    print("\nEnrolled Students")
    print("-" * 40)

    for student_id, details in students.items():
        print(f"ID     : {student_id}")
        print(f"Name   : {details['Name']}")
        print(f"Course : {details['Course']}")
        print("-" * 40)


def search_student():
    """Search for a student using Student ID."""
    student_id = input("Enter Student ID to search: ")

    if student_id in students:
        details = students[student_id]
        print("\nStudent Found")
        print(f"ID     : {student_id}")
        print(f"Name   : {details['Name']}")
        print(f"Course : {details['Course']}\n")
    else:
        print("Student not found.\n")


def remove_student():
    """Remove a student from the system."""
    student_id = input("Enter Student ID to remove: ")

    if student_id in students:
        del students[student_id]
        print("Student removed successfully.\n")
    else:
        print("Student not found.\n")


def menu():
    """Display the main menu."""
    while True:
        print("\n===== Student Course Management System =====")
        print("1. Add Student")
        print("2. Display Students")
        print("3. Search Student")
        print("4. Remove Student")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            display_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            remove_student()
        elif choice == "5":
            print("Exiting program...")
            break
        else:
            print("Invalid choice. Please try again.\n")


if __name__ == "__main__":
    menu()