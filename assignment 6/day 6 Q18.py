class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

class Company:
    def __init__(self):
        self.employees = []

    def add_employee(self, employee):
        self.employees.append(employee)

    def display(self):
        print("Employee Details:")
        for employee in self.employees:
            print("Name:", employee.name)
            print("Salary:", employee.salary)

# Creating Employee objects
e1 = Employee("Sonal", 25000)
e2 = Employee("Rushi", 30000)
e3 = Employee("Shubham", 35000)

# Creating Company object
c1 = Company()

# Adding employees
c1.add_employee(e1)
c1.add_employee(e2)
c1.add_employee(e3)

# Display details
c1.display()