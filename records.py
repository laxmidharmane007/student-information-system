def view_students(students):

    if not students:
        print("No student records found!")
        return

    print("\n----- STUDENT RECORDS -----")

    for student in students:

        print("----------------------")
        print("USN:", student["USN"])
        print("Name:", student["Name"])
        print("Department:", student["Department"])
        print("Semester:", student["Semester"])
        print("Email:", student["Email"])

        print("----------------------")