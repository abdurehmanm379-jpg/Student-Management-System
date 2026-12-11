
from storage import load_students, save_students


def add_student():
    students = load_students()

    student_id = input("Enter Student ID: ")

    for student in students:
        if student["id"] == student_id:
            print("Student ID already exists!")
            return

    name = input("Enter Student Name: ")
    age = input("Enter Student Age: ")
    course = input("Enter Course: ")
    
    try:
        marks = float(input("Enter Marks: "))

        if marks < 0 or marks > 100:
            print("Marks must be between 0 and 100!")
            return

    except ValueError:
        print("Please enter valid marks!")
        return

    new_student = {
        "id": student_id,
        "name": name,
        "age": age,
        "course": course,
        "marks": marks
    }

    students.append(new_student)
    save_students(students)

    print("Student added successfully!")


def view_students():
    students = load_students()

    if not students:
        print("No student records found!")
        return

    print("\n===== STUDENT RECORDS =====")

    for student in students:
        print("-------------------------")
        print("ID:", student["id"])
        print("Name:", student["name"])
        print("Age:", student["age"])
        print("Course:", student["course"])
        print("Marks:", student["marks"])


def search_student():
    students = load_students()

    student_id = input("Enter Student ID: ")

    for student in students:
        if student["id"] == student_id:
            print("Student Found!")
            print(student)
            return

    print("Student not found!")


def update_student():
    students = load_students()

    student_id = input("Enter Student ID to update: ")

    for student in students:
        if student["id"] == student_id:

            student["name"] = input("Enter New Name: ")
            student["age"] = input("Enter New Age: ")
            student["course"] = input("Enter New Course: ")

            try:
                marks = float(input("Enter New Marks: "))

                if marks < 0 or marks > 100:
                    print("Marks must be between 0 and 100!")
                    return

                student["marks"] = marks

            except ValueError:
                print("Invalid marks!")
                return

            save_students(students)

            print("Student updated successfully!")
            return

    print("Student not found!")


def delete_student():
    students = load_students()

    student_id = input("Enter Student ID to delete: ")

    for student in students:
        if student["id"] == student_id:

            students.remove(student)
            save_students(students)

            print("Student deleted successfully!")
            return

    print("Student not found!")


def calculate_average():
    students = load_students()

    if not students:
        print("No student records found!")
        return

    total = 0

    for student in students:
        total += float(student["marks"])

    average = total / len(students)

    print("Average Marks:", round(average, 2))
