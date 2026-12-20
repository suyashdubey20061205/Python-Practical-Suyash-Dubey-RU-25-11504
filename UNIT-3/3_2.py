
# Unit 3 - Q3.2
# University Employee & Payroll System

# Base Class
class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        print("ID:", self.emp_id)
        print("Name:", self.name)
        print("Department:", self.department)


# Full Time Employee
class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, dept, salary, hra, da, bonus):
        super().__init__(emp_id, name, dept, salary)
        self.hra = hra
        self.da = da
        self.bonus = bonus

    def calculate_salary(self):
        return self.base_salary + self.hra + self.da + self.bonus


# Part Time Employee
class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, dept, rate, hours):
        super().__init__(emp_id, name, dept, 0)
        self.rate = rate
        self.hours = hours

    def calculate_salary(self):
        return self.rate * self.hours


# Intern
class Intern(Employee):
    def __init__(self, emp_id, name, dept, stipend, attendance):
        super().__init__(emp_id, name, dept, 0)
        self.stipend = stipend
        self.attendance = attendance

    def calculate_salary(self):
        return self.stipend * self.attendance / 100


# Main Program
employees = []

n = int(input("Enter number of employees: "))

for i in range(n):
    print("\n1. Full Time Employee")
    print("2. Part Time Employee")
    print("3. Intern")

    choice = int(input("Enter employee type: "))

    emp_id = input("Enter employee ID: ")
    name = input("Enter name: ")
    dept = input("Enter department: ")

    if choice == 1:
        salary = float(input("Enter base salary: "))
        hra = float(input("Enter HRA: "))
        da = float(input("Enter DA: "))
        bonus = float(input("Enter bonus: "))

        emp = FullTimeEmployee(
            emp_id, name, dept, salary, hra, da, bonus
        )

    elif choice == 2:
        rate = float(input("Enter hourly rate: "))
        hours = float(input("Enter hours worked: "))

        emp = PartTimeEmployee(
            emp_id, name, dept, rate, hours
        )

    elif choice == 3:
        stipend = float(input("Enter fixed stipend: "))
        attendance = float(input("Enter attendance percentage: "))

        emp = Intern(
            emp_id, name, dept, stipend, attendance
        )

    else:
        print("Invalid employee type")
        continue

    employees.append(emp)


# Payroll Report
print("\n===== MONTHLY PAYROLL REPORT =====")

total = 0

for emp in employees:
    emp.display_info()
    salary = emp.calculate_salary()

    print("Monthly Salary:", salary)
    print("-------------------------")

    total += salary

print("Total Payroll Expenditure:", total)
