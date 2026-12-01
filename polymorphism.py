class Employee:
  def __init__(self):
    self.id=input("Enter the id:")
    self.name=input("Enter the name:")
    self.department=input("Enter the department:")

  def display(self):
    print("ID:",self.id)
    print("Name:",self.name)
    print("Department:",self.department)

  def calculate_salary(self):
    pass

class Permanent_emp(Employee):  
  def calculate_salary(self):
    basic_sal=int(input("Enter the basic salary:"))
    bonus=int(input("Enter the bonus:"))
    total_sal=basic_sal+bonus
    super().display()
    print("Total Salary:",total_sal)

class Contract_emp(Employee):
  def calculate_salary(self):
    working_hours=int(input("Enter the working hours:"))
    hourly_rate=int(input("Enter the hourly rate:"))
    total_sal=working_hours*hourly_rate*30
    super().display()
    print("Total Salary:",total_sal)

class Intern(Employee):
  def calculate_salary(self):
    num_of_days=int(input("Enter the number of days:"))
    daily_rate=int(input("Enter the daily rate:"))
    total_sal=num_of_days*daily_rate
    super().display()
    print("Total Salary:",total_sal)

def emp(obj):
  obj.calculate_salary()

while True:
  print("\n1.Permanent Employee\n2.Contract Employee\n3.Intern\n4.Exit")
  choice=int(input("Enter your choice:"))
  if choice==1:
    p=Permanent_emp()
    emp(p)
  elif choice==2:
    c=Contract_emp()
    emp(c)
  elif choice==3:
    i=Intern()
    emp(i)
  elif choice==4:
    break
  else:
    print("Invalid choice")

# Output
1.Permanent Employee
2.Contract Employee
3.Intern
4.Exit
Enter your choice:3
Enter the id:101
Enter the name:Jency
Enter the department:Developing
Enter the number of days:30
Enter the daily rate:500
ID: 101
Name: Jency
Department: Developing
Total Salary: 15000

1.Permanent Employee
2.Contract Employee
3.Intern
4.Exit
Enter your choice:4
