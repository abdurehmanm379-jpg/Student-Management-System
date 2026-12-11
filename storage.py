
import csv

FILE_NAME = "students.csv"

def load_students():
    students = []

    try:
        with open(FILE_NAME, "r", newline="") as file:
            reader = csv.DictReader(file)

            for row in reader:
                students.append(row)

    except FileNotFoundError:
        pass

    return students


def save_students(students):
    with open(FILE_NAME, "w", newline="") as file:

        fieldnames = ["id", "name", "age", "course", "marks"]

        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()
        writer.writerows(students)
