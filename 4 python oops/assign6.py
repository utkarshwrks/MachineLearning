from abc import ABC, abstractmethod

# Abstract Class
class Employee(ABC):

    @abstractmethod
    def calculate_salary(self):
        pass


# Subclass Intern
class Intern(Employee):

    def calculate_salary(self):
        print("Intern Salary: 20,000")


# Subclass FullTimeEmployee
class FullTimeEmployee(Employee):

    def calculate_salary(self):
        print("Full Time Employee Salary: 50,000")


# Subclass ContractEmployee
class ContractEmployee(Employee):

    def calculate_salary(self):
        print("Contract Employee Salary: 30,000")


# Example Usage
i = Intern()
f = FullTimeEmployee()
c = ContractEmployee()

i.calculate_salary()
f.calculate_salary()
c.calculate_salary()