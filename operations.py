def search_student(students):

    usn = input("Enter USN to search: ")

    for student in students:

        if student["USN"] == usn:

            print("\nStudent Found!")
            print(student)
            return

    print("Student not found!")


def update_student(students):

    usn = input("Enter USN to update: ")

    for student in students:

        if student["USN"] == usn:

            print("Enter new details:")

            name = input("New Name: ")
            department = input("New Department: ")
            semester = input("New Semester: ")
            email = input("New Email: ")

            if not all([name, department, semester, email]):
                print("All fields are required!")
                return

            student["Name"] = name
            student["Department"] = department
            student["Semester"] = semester
            student["Email"] = email

            print("Student details updated!")
            return

    print("Student not found!")