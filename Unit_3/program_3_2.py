
class Employee:
    def __init__(self, emp_id, name, basic_salary):
        self.emp_id = emp_id
        self.name = name
        self.basic_salary = basic_salary

    def calculate_salary(self):
        return self.basic_salary

    def display(self):
        print("\nEmployee ID:", self.emp_id)
        print("Name:", self.name)
        print("Basic Salary:", self.basic_salary)
        print("Total Salary:", self.calculate_salary())


class TeachingStaff(Employee):
    def calculate_salary(self):
        allowance = self.basic_salary * 0.20
        return self.basic_salary + allowance


class NonTeachingStaff(Employee):
    def calculate_salary(self):
        allowance = self.basic_salary * 0.10
        return self.basic_salary + allowance


employees = []

while True:
    print("\n--- UNIVERSITY PAYROLL SYSTEM ---")
    print("1. Add Teaching Staff")
    print("2. Add Non-Teaching Staff")
    print("3. Display All Employees")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        emp_id = input("Enter Employee ID: ")
        name = input("Enter Name: ")
        salary = float(input("Enter Basic Salary: "))

        employee = TeachingStaff(emp_id, name, salary)
        employees.append(employee)
        print("Teaching staff added successfully.")

    elif choice == "2":
        emp_id = input("Enter Employee ID: ")
        name = input("Enter Name: ")
        salary = float(input("Enter Basic Salary: "))

        employee = NonTeachingStaff(emp_id, name, salary)
        employees.append(employee)
        print("Non-teaching staff added successfully.")

    elif choice == "3":
        if employees:
            for employee in employees:
                employee.display()
                print("-----------------------")
        else:
            print("No employee records found.")

    elif choice == "4":
        print("Thank you!")
        break

    else:
        print("Invalid choice. Try again.")

