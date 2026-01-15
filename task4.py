class Employee:
    def __init__(self, salary):
        self._salary = salary

    def get_salary(self):
        return self._salary

    def get_role(self):
        return "Employee"

class Manager(Employee):
    def get_role(self):
        return "Manager"

    def get_bonus(self):
        return self._salary * 0.1

def show_employees(workers):
    for w in workers:
        print(w.get_role(), "-", w.get_salary())

e = Employee(1000)
m = Manager(2000)

show_employees([e, m])
