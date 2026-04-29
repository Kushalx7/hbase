from student_service import (
    add_student,
    view_student,
    view_all_students,
    update_marks,
    delete_student,
    batch_insert_students,
    import_from_csv,
    search_by_department
)


def print_student(student):
    for key, value in student.items():
        print(f"{key}: {value}")


def main():
    while True:
        print("\n===== HBase Student Performance Analytics System =====")
        print("1. Add student")
        print("2. View student by ID")
        print("3. View all students")
        print("4. Update marks")
        print("5. Delete student")
        print("6. Batch insert sample students")
        print("7. Import students from CSV")
        print("8. Search students by department")
        print("9. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            student_id = input("Student ID: ")
            name = input("Name: ")
            age = input("Age: ")
            department = input("Department: ")
            course = input("Course: ")
            marks = input("Marks: ")

            add_student(student_id, name, age, department, course, marks)
            print("Student added successfully.")

        elif choice == "2":
            student_id = input("Enter student ID: ")
            student = view_student(student_id)

            if student:
                print_student(student)
            else:
                print("Student not found.")

        elif choice == "3":
            students = view_all_students()

            if not students:
                print("No students found.")
            else:
                for student in students:
                    print("\n----------------")
                    print_student(student)

        elif choice == "4":
            student_id = input("Enter student ID: ")
            marks = input("Enter new marks: ")

            update_marks(student_id, marks)
            print("Marks updated successfully.")

        elif choice == "5":
            student_id = input("Enter student ID: ")

            delete_student(student_id)
            print("Student deleted successfully.")

        elif choice == "6":
            batch_insert_students()
            print("Sample students inserted successfully.")

        elif choice == "7":
            import_from_csv("students.csv")
            print("CSV data imported successfully.")

        elif choice == "8":
            department = input("Enter department: ")
            students = search_by_department(department)

            if not students:
                print("No students found in this department.")
            else:
                for student in students:
                    print("\n----------------")
                    print_student(student)

        elif choice == "9":
            print("Program closed.")
            break

        else:
            print("Invalid choice. Try again.")


main()