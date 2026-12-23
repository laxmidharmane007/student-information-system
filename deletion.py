def delete_student(students):

    usn = input("Enter USN to delete: ")

    for student in students:

        if student["USN"] == usn:

            students.remove(student)

            print("Student deleted successfully!")
            return

    print("Student not found!")