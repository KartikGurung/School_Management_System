from students import (
    Student,
    add_student,
    search_student,
    delete_student,
    view_all_student,
    get_topper,
    update_marks
)

def menu():
    student_list = []

    while True:
        print("\n==============================")
        print(" Student Management System")
        print("==============================")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Update Marks")
        print("5. Delete Student")
        print("6. Show Topper")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_student(student_list)

        elif choice == "2":
            view_all_student(student_list)

        elif choice == "3":
            search_student(student_list)

        elif choice == "4":
            update_marks(student_list)

        elif choice == "5":
            delete_student(student_list)

        elif choice == "6":
            topper = get_topper(student_list)

            if topper:
                print("\nTopper Details")
                topper.get_details()
            else:
                print("No students found.")

        elif choice == "7":
            print("Thank You!")
            break

        else:
            print("Invalid Choice.")

if __name__ == "__main__":
    menu()