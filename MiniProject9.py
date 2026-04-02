# Course Enrollment System
students = {}

def add_student():
    name = input("Enter student name: ")
    courses = input("Enter courses (comma separated): ").split(",")
    courses = [c.strip() for c in courses]
    students[name] = courses
    print("Student added")

# 2. Update Courses for a Student
def update_course():
    name = input("Enter student name to update courses: ")

    if name in students:
        new_course = input("Enter new course to add: ")
        students[name].append(new_course)
        print("Course updated")
    else:
        print("Student not found")

# 3. Display Student Details with Courses
def display_student():
    name = input("Enter student name to display details: ")

    if name in students:
        print("Student Name:", name)
        print("Enrolled Courses:")
        for course in students[name]:
            print("-", course)
    else:
        print("Student not found")

def main():
    while True:
        print("\n1. Add Student")
        print("2. Update Course")
        print("3. Display Student")
        print("4. Exit")

        choice = int(input("Enter your choice: "))

        if choice == 1:
            add_student()
        elif choice == 2:
            update_course()
        elif choice == 3:
            display_student()
        elif choice == 4:
            break
        else:
            print("Invalid choice")

main()