def show_menu():
    print("\nStudent Management System")
    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Exit")


def add_student(students):
    roll_no = input("Enter roll number: ").strip()

    if roll_no in students:
        print("A student with this roll number already exists!")
        return

    name = input("Enter student name: ").strip()

    # marks input validation (basic)
    marks_input = input("Enter marks (0-100): ").strip()
    if not marks_input.isdigit():
        print("Invalid marks. Please enter a number (0-100).")
        return

    marks = int(marks_input)
    if marks < 0 or marks > 100:
        print("Marks should be between 0 and 100.")
        return

    students[roll_no] = {"name": name, "marks": marks}
    print("Student added successfully!")


def view_students(students):
    if not students:
        print("No students found.")
        return

    print("\n--- All Students ---")
    print("Roll No\tName\t\tMarks")
    print("-" * 30)

    for roll_no, info in students.items():
        name = info["name"]
        marks = info["marks"]
        print(f"{roll_no}\t{name}\t\t{marks}")


def search_student(students):
    roll_no = input("Enter roll number to search: ").strip()

    if roll_no not in students:
        print("Student not found.")
        return

    info = students[roll_no]
    print("\nStudent Found:")
    print(f"Roll No: {roll_no}")
    print(f"Name   : {info['name']}")
    print(f"Marks  : {info['marks']}")


def delete_student(students):
    roll_no = input("Enter roll number to delete: ").strip()

    if roll_no not in students:
        print("Student not found.")
        return

    del students[roll_no]
    print("Student deleted successfully!")


def main():
    students = {}

    while True:
        show_menu()
        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            add_student(students)
        elif choice == "2":
            view_students(students)
        elif choice == "3":
            search_student(students)
        elif choice == "4":
            delete_student(students)
        elif choice == "5":
            print("Exiting program. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()
