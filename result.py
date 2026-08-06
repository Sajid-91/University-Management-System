import csv

FILE = "data/results.csv"

def add_result():
    student_id = input("Enter Student ID: ")
    course_code = input("Enter Course Code: ")
    grade = input("Enter Grade: ")
    cgpa = input("Enter CGPA: ")

    with open(FILE, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([student_id, course_code, grade, cgpa])

    print("Result added successfully!")

def view_results():
    with open(FILE, "r") as file:
        reader = csv.reader(file)

        print("\nResult List:")
        for row in reader:
            print(row)

def search_result():
    student_id = input("Enter Student ID: ")

    with open(FILE, "r") as file:
        reader = csv.reader(file)

        for row in reader:
            if row[0] == student_id:
                print(row)