def add_student(students):

    usn = input("Enter USN: ")

    for student in students:
        if student["USN"] == usn:
            print("Student already exists!")
            return

    name = input("Enter Name: ")
    department = input("Enter Department: ")
    semester = input("Enter Semester: ")
    email = input("Enter Email: ")

    if not all([usn, name, department, semester, email]):
        print("All fields are required!")
        return

    student = {
        "USN": usn,
        "Name": name,
        "Department": department,
        "Semester": semester,
        "Email": email
    }

    students.append(student)

    print("Student registered successfully!")