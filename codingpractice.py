import re
from datetime import datetime


class Employee:
    """Employee Model"""

    def __init__(self, employee_id, name, email, department, designation, joining_date):
        self.employee_id = employee_id
        self.name = name
        self.email = email
        self.department = department
        self.designation = designation
        self.joining_date = joining_date

    def __str__(self):
        return (
            f"ID: {self.employee_id}\n"
            f"Name: {self.name}\n"
            f"Email: {self.email}\n"
            f"Department: {self.department}\n"
            f"Designation: {self.designation}\n"
            f"Joining Date: {self.joining_date}"
        )


class EmployeeService:
    """Business Logic Layer"""

    def __init__(self):
        self.employees = {}

    def add_employee(self, employee):
        if employee.employee_id in self.employees:
            print("Employee ID already exists.")
            return False

        self.employees[employee.employee_id] = employee
        print("Employee added successfully.")
        return True

    def view_employees(self):
        if not self.employees:
            print("No employees found.")
            return

        for employee in sorted(
            self.employees.values(),
            key=lambda emp: emp.name.lower()
        ):
            print(employee)
            print("-" * 40)

    def search_employee(self, employee_id):
        employee = self.employees.get(employee_id)

        if employee:
            print(employee)
        else:
            print("Employee not found.")

    def update_employee(self, employee_id):
        employee = self.employees.get(employee_id)

        if not employee:
            print("Employee not found.")
            return

        print("Leave field blank to keep existing value.")

        name = input(f"Name ({employee.name}): ").strip()
        email = input(f"Email ({employee.email}): ").strip()
        department = input(f"Department ({employee.department}): ").strip()
        designation = input(f"Designation ({employee.designation}): ").strip()

        if name:
            employee.name = name

        if email and Validator.is_valid_email(email):
            employee.email = email

        if department:
            employee.department = department

        if designation:
            employee.designation = designation

        print("Employee updated successfully.")

    def delete_employee(self, employee_id):
        if employee_id in self.employees:
            del self.employees[employee_id]
            print("Employee deleted successfully.")
        else:
            print("Employee not found.")

    def filter_by_department(self, department):
        filtered = [
            emp for emp in self.employees.values()
            if emp.department.lower() == department.lower()
        ]

        if not filtered:
            print("No employees found in this department.")
            return

        for employee in filtered:
            print(employee)
            print("-" * 40)


class Validator:
    """Validation Utility"""

    EMAIL_PATTERN = r"^[\w\.-]+@[\w\.-]+\.\w+$"

    @staticmethod
    def is_valid_email(email):
        return re.match(Validator.EMAIL_PATTERN, email) is not None

    @staticmethod
    def is_valid_date(date_string):
        try:
            datetime.strptime(date_string, "%Y-%m-%d")
            return True
        except ValueError:
            return False


def create_employee():
    while True:
        employee_id = input("Enter Employee ID: ").strip()

        if employee_id:
            break

        print("Employee ID cannot be empty.")

    while True:
        name = input("Enter Name: ").strip()

        if name:
            break

        print("Name cannot be empty.")

    while True:
        email = input("Enter Email: ").strip()

        if Validator.is_valid_email(email):
            break

        print("Invalid email format.")

    department = input("Enter Department: ").strip()
    designation = input("Enter Designation: ").strip()

    while True:
        joining_date = input("Enter Joining Date (YYYY-MM-DD): ").strip()

        if Validator.is_valid_date(joining_date):
            break

        print("Invalid date format.")

    return Employee(
        employee_id,
        name,
        email,
        department,
        designation,
        joining_date
    )


def display_menu():
    print("\n===== Employee Management System =====")
    print("1. Add Employee")
    print("2. View Employees")
    print("3. Search Employee")
    print("4. Update Employee")
    print("5. Delete Employee")
    print("6. Filter By Department")
    print("7. Exit")


def main():
    service = EmployeeService()

    while True:
        display_menu()

        choice = input("Enter your choice: ").strip()

        try:
            if choice == "1":
                employee = create_employee()
                service.add_employee(employee)

            elif choice == "2":
                service.view_employees()

            elif choice == "3":
                employee_id = input("Enter Employee ID: ").strip()
                service.search_employee(employee_id)

            elif choice == "4":
                employee_id = input("Enter Employee ID: ").strip()
                service.update_employee(employee_id)

            elif choice == "5":
                employee_id = input("Enter Employee ID: ").strip()
                service.delete_employee(employee_id)

            elif choice == "6":
                department = input("Enter Department: ").strip()
                service.filter_by_department(department)

            elif choice == "7":
                print("Exiting application...")
                break

            else:
                print("Invalid choice. Try again.")

        except Exception as error:
            print(f"An error occurred: {error}")


if __name__ == "__main__":
    main()
    