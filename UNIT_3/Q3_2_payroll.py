# Name: Archana Choure
# Roll No: RU-25-10267
# Unit: 3
# Question: 3.2


# ---------- BASE CLASS ----------
class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        print(f"ID: {self.emp_id} | Name: {self.name} | Dept: {self.department}")
        print(f"   Type: Employee | Salary: Rs.{self.calculate_salary():.2f}")


# ---------- FULL TIME EMPLOYEE ----------
class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, hra_percent, da_percent, bonus):
        super().__init__(emp_id, name, department, base_salary)
        self.hra_percent = hra_percent
        self.da_percent = da_percent
        self.bonus = bonus

    def calculate_salary(self):                       # method overriding
        hra = self.base_salary * self.hra_percent / 100
        da = self.base_salary * self.da_percent / 100
        return self.base_salary + hra + da + self.bonus

    def display_info(self):                           # method overriding
        hra = self.base_salary * self.hra_percent / 100
        da = self.base_salary * self.da_percent / 100
        print(f"ID: {self.emp_id} | Name: {self.name} | Dept: {self.department}")
        print(f"   Type: Full-Time | Base: Rs.{self.base_salary:.2f} | HRA: Rs.{hra:.2f} "
              f"| DA: Rs.{da:.2f} | Bonus: Rs.{self.bonus:.2f}")
        print(f"   Total Salary: Rs.{self.calculate_salary():.2f}")


# ---------- PART TIME EMPLOYEE ----------
class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, 0)    # part-time ki base salary nahi hoti
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked

    def display_info(self):
        print(f"ID: {self.emp_id} | Name: {self.name} | Dept: {self.department}")
        print(f"   Type: Part-Time | Rate: Rs.{self.hourly_rate:.2f}/hr | Hours: {self.hours_worked}")
        print(f"   Total Salary: Rs.{self.calculate_salary():.2f}")


# ---------- INTERN ----------
class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_percent):
        super().__init__(emp_id, name, department, stipend)
        self.attendance_percent = attendance_percent

    def calculate_salary(self):
        # attendance factor: 100% attendance = poora stipend
        return self.base_salary * self.attendance_percent / 100

    def display_info(self):
        print(f"ID: {self.emp_id} | Name: {self.name} | Dept: {self.department}")
        print(f"   Type: Intern | Stipend: Rs.{self.base_salary:.2f} | Attendance: {self.attendance_percent}%")
        print(f"   Total Salary: Rs.{self.calculate_salary():.2f}")


# ---------- INPUT HELPERS ----------
def read_float(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Please enter a valid number.")


employees = []     # list mein mixed objects (polymorphism)


def add_employee():
    print("\nEmployee type: 1. Full-Time   2. Part-Time   3. Intern")
    kind = input("Enter type (1-3): ")
    if kind not in ["1", "2", "3"]:
        print("Invalid type.")
        return

    emp_id = input("Employee ID: ")
    name = input("Name: ")
    dept = input("Department: ")

    if kind == "1":
        base = read_float("Base salary: ")
        hra = read_float("HRA (% of base): ")
        da = read_float("DA (% of base): ")
        bonus = read_float("Bonus amount: ")
        employees.append(FullTimeEmployee(emp_id, name, dept, base, hra, da, bonus))
    elif kind == "2":
        rate = read_float("Hourly rate: ")
        hours = read_float("Hours worked this month: ")
        employees.append(PartTimeEmployee(emp_id, name, dept, rate, hours))
    else:
        stipend = read_float("Fixed stipend: ")
        att = read_float("Attendance (%): ")
        employees.append(Intern(emp_id, name, dept, stipend, att))
    print("Employee added successfully!")


def payroll_report():
    if not employees:
        print("No employees added yet.")
        return
    print("\n" + "=" * 60)
    print("            MONTHLY PAYROLL REPORT")
    print("=" * 60)
    total = 0
    for emp in employees:
        emp.display_info()          # polymorphism: har object apna display_info chalata hai
        print("-" * 60)
        total += emp.calculate_salary()
    print(f"TOTAL MONTHLY EXPENDITURE: Rs.{total:.2f}")
    print("=" * 60)


# ---------- MAIN MENU ----------
while True:
    print("\n========== PAYROLL MENU ==========")
    print("1. Add employee")
    print("2. Generate payroll report")
    print("3. Exit")
    choice = input("Enter your choice (1-3): ")

    if choice == "1":
        add_employee()
    elif choice == "2":
        payroll_report()
    elif choice == "3":
        print("Program ended. Bye!")
        break
    else:
        print("Invalid choice, try again.")