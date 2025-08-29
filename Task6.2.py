class Employee:
    def __init__(self, name, base_salary):
        self.name = name
        self.base_salary = base_salary

    def calculate_salary(self):
        raise NotImplementedError("Subclasses must implement this method")


class RegularEmployee(Employee):
    def __init__(self, name, base_salary, benefits=0):
        super().__init__(name, base_salary)
        self.benefits = benefits

    def calculate_salary(self):
        return self.base_salary + self.benefits


class ContractEmployee(Employee):
    def __init__(self, name, base_salary, contract_allowance=0):
        super().__init__(name, base_salary)
        self.contract_allowance = contract_allowance

    def calculate_salary(self):
        return self.base_salary + self.contract_allowance


class Manager(Employee):
    def __init__(self, name, base_salary, bonus=0):
        super().__init__(name, base_salary)
        self.bonus = bonus

    def calculate_salary(self):
        return self.base_salary + self.bonus


employees = [
    RegularEmployee("Shiva", 50000, benefits=8000),
    ContractEmployee("Sijo", 40000, contract_allowance=5000),
    Manager("Riya", 70000, bonus=20000)
]

for emp in employees:
    print(f"{emp.name}: Salary = {emp.calculate_salary()}")
