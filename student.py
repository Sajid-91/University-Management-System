import csv

FILE = "data/students.csv"


def add_student():
    student_id = input("Enter Student ID: ")
    name = input("Enter Name: ")
    department = input("Enter Department: ")
    semester = input("Enter Semester: ")

    with open(FILE, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(
            [student_id, name, department, semester]
        )

    print("Student added successfully!")


def view_students():
    with open(FILE, "r") as file:
        reader = csv.reader(file)

        print("\nStudent List:")
        for row in reader:
            print(row)


def search_student():
    search_id = input("Enter Student ID: ")

    with open(FILE, "r") as file:
        reader = csv.reader(file)

        for row in reader:
            if row[0] == search_id:
                print("Student Found:")
                print(row)
                return

    print("Student not found")