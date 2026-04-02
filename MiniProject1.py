# Employee Management System

employees = []

# 1. To Add New Employee
def add_employee():
    name = input("Enter name: ")
    age = input("Enter age: ")
    role = input("Enter role: ")
    salary = input("Enter salary: ")

    emp = {
        "name": name,
        "age": age,
        "role": role,
        "salary": salary
    }

    employees.append(emp)
    print("Employee added successfully")


# 2. Update Employee Details
def update_employee():
    name = input("Enter employee name to update: ")

    for emp in employees:
        if emp["name"] == name:
            print("Employee found. Enter new details:")
            emp["age"] = input("Enter age: ")
            emp["role"] = input("Enter role: ")
            emp["salary"] = input("Enter salary: ")
            print("Employee updated!")
            return

    print("Employee not found!")


# 3. Delete Employee
def delete_employee():
    name = input("Enter employee name to delete: ")

    for emp in employees:
        if emp["name"] == name:
            employees.remove(emp)
            print("Employee deleted!")
            return

    print("Employee not found!")


# 4. Display All Employees
def display_employees():
    if not employees:
        print("No employees to display!")
        return

    print("===== Employee List =====")
    for emp in employees:
        print(f"Name: {emp['name']}, Age: {emp['age']}, Role: {emp['role']}, Salary: {emp['salary']}")
    print()


# Menu
while True:
    print("===== Employee Management System =====")
    print("1. Add Employee")
    print("2. Update Employee")
    print("3. Delete Employee")
    print("4. Display All Employees")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_employee()
    elif choice == "2":
        update_employee()
    elif choice == "3":
        delete_employee()
    elif choice == "4":
        display_employees()
    elif choice == "5":
        print("Closed")
        break
    else:
        print("Invalid choice! Try again")