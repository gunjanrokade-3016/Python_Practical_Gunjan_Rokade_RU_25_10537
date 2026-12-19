# Question: 3.2 - University Employee & Payroll System
#Gunjan_Rokade_10537

class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary
 
    def calculate_salary(self):
        return self.base_salary
 
    def display_info(self):
        return f"{self.emp_id:<6}{self.name:<14}{self.department:<12}"
 
 
class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, hra_pct, da_pct, bonus):
        super().__init__(emp_id, name, department, base_salary)
        self.hra_pct, self.da_pct, self.bonus = hra_pct, da_pct, bonus
 
    def calculate_salary(self):
        hra = self.base_salary * self.hra_pct / 100
        da = self.base_salary * self.da_pct / 100
        return self.base_salary + hra + da + self.bonus
 
    def display_info(self):
        return super().display_info() + f"{'Full-Time':<11}"
 
 
class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate, self.hours = hourly_rate, hours
 
    def calculate_salary(self):
        return self.hourly_rate * self.hours
 
    def display_info(self):
        return super().display_info() + f"{'Part-Time':<11}"
 
 
class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_pct):
        super().__init__(emp_id, name, department, stipend)
        self.attendance_pct = attendance_pct
 
    def calculate_salary(self):
        return self.base_salary * (self.attendance_pct / 100)
 
    def display_info(self):
        return super().display_info() + f"{'Intern':<11}"
 
 
staff = [
    FullTimeEmployee(101, "Dr. Sharma", "Physics", 60000, 20, 10, 5000),
    FullTimeEmployee(102, "Prof. Verma", "Computer", 75000, 20, 10, 8000),
    PartTimeEmployee(201, "Anita", "Maths", 500, 80),
    PartTimeEmployee(202, "Rahul", "English", 450, 64),
    Intern(301, "Neha", "Computer", 10000, 90),
    Intern(302, "Karan", "Physics", 8000, 75),
]
 
print("=" * 62)
print(f"{'MONTHLY PAYROLL REPORT':^62}")
print("=" * 62)
print(f"{'ID':<6}{'Name':<14}{'Dept':<12}{'Type':<11}{'Salary':>10}")
print("-" * 62)
total = 0
for emp in staff:                       # polymorphism: same call, different behaviour
    sal = emp.calculate_salary()
    total += sal
    print(emp.display_info() + f"{sal:>10.2f}")
print("-" * 62)
print(f"{'TOTAL EXPENDITURE':<43}{total:>10.2f}")
