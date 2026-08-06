import csv

FILE = "data/courses.csv"


def add_course():
    code = input("Enter Course Code: ")
    name = input("Enter Course Name: ")
    credit = input("Enter Credit: ")

    with open(FILE, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([code, name, credit])

    print("Course added successfully!")


def view_courses():
    with open(FILE, "r") as file:
        reader = csv.reader(file)

        print("\nCourse List:")
        for row in reader:
            print(row)


def search_course():
    search_code = input("Enter Course Code: ")

    with open(FILE, "r") as file:
        reader = csv.reader(file)

        for row in reader:
            if row[0] == search_code:
                print("Course Found:")
                print(row)
                return

    print("Course not found")