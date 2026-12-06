import mysql.connector
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="jenz",
    database="employee_db"
)
cursor = db.cursor()
def create_employee():
    emp_id = int(input("Enter Employee ID: "))
    name = input("Enter Name: ")
    age = int(input("Enter Age: "))
    department = input("Enter Department: ")
    salary = int(input("Enter Salary: "))
    sql = "INSERT INTO employees VALUES (%s, %s, %s, %s, %s)"
    values = (emp_id, name, age, department, salary)
    cursor.execute(sql, values)
    db.commit()
    print("Employee Added Successfully!")

def read_employee():
    cursor.execute("SELECT * FROM employees")
    result = cursor.fetchall()
    for row in result:
        print(row)

def update_employee():
    emp_id = int(input("Enter Employee ID to update: "))
    name = input("Enter New Name: ")
    age = int(input("Enter New Age: "))
    department = input("Enter New Department: ")
    salary = int(input("Enter New Salary: "))
    sql = """UPDATE employees
             SET name=%s, age=%s, department=%s, salary=%s
             WHERE emp_id=%s"""
    values = (name, age, department, salary, emp_id)
    cursor.execute(sql, values)
    db.commit()
    if cursor.rowcount > 0:
        print("Employee Updated Successfully!")
    else:
        print("Employee Not Found!")


def delete_employee():
    emp_id = int(input("Enter Employee ID to delete: "))
    sql = "DELETE FROM employees WHERE emp_id=%s"
    values = (emp_id,)
    cursor.execute(sql, values)
    db.commit()
    if cursor.rowcount > 0:
        print("Employee Deleted Successfully!")
    else:
        print("Employee Not Found!")

while True:
    print("\n--- EMPLOYEE MANAGEMENT SYSTEM ---")
    print("1. Create Employee")
    print("2. Read Employee")
    print("3. Update Employee")
    print("4. Delete Employee")
    print("5. Exit")
    choice = input("Enter your choice: ")
    if choice == "1":
        create_employee()
    elif choice == "2":
        read_employee()
    elif choice == "3":
        update_employee()
    elif choice == "4":
        delete_employee()
    elif choice == "5":
        print("Thank You!")
        break
    else:
        print("Invalid Choice!")

cursor.close()
db.close()

# output

--- EMPLOYEE MANAGEMENT SYSTEM ---
1. Create Employee
2. Read Employee
3. Update Employee
4. Delete Employee
5. Exit
Enter your choice: 1
Enter Employee ID: 101
Enter Name: Jency
Enter Age: 21
Enter Department: FullStack
Enter Salary: 35000
Employee Added Successfully!

--- EMPLOYEE MANAGEMENT SYSTEM ---
1. Create Employee
2. Read Employee
3. Update Employee
4. Delete Employee
5. Exit
Enter your choice: 2
(101, 'Jency', 21, 'FullStack', 35000)

--- EMPLOYEE MANAGEMENT SYSTEM ---
1. Create Employee
2. Read Employee
3. Update Employee
4. Delete Employee
5. Exit
Enter your choice: 3
Enter Employee ID to update: 101
Enter New Name: Jency
Enter New Age: 21
Enter New Department: Software 
Enter New Salary: 45000
Employee Updated Successfully!

--- EMPLOYEE MANAGEMENT SYSTEM ---
1. Create Employee
2. Read Employee
3. Update Employee
4. Delete Employee
5. Exit
Enter your choice: 4
Enter Employee ID to delete: 101
Employee Deleted Successfully!
