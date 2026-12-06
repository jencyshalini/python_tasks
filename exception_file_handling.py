students = ["Arun", "Priya", "John", "David", "Sara"]
try:
    index = int(input("Enter index number (0-4): "))
    print("Student Name:", students[index])
except IndexError:
    print("Invalid Index! Please enter between 0 and 4.")
except ValueError:
    print("Invalid Input! Please enter a number.")

# Output
Enter index number (0-4): 4
Student Name: Sara


name = input("Enter student name: ")
age = input("Enter age: ")
course = input("Enter course: ")
f = open("student.txt", "w")
f.write("Name: " + name + "\n")
f.write("Age: " + age + "\n")
f.write("Course: " + course + "\n")
f.close()
f = open("student.txt", "r")
print("\nStudent Details:")
print(f.read())
f.close()

# Output
Enter student name: Jency
Enter age: 21
Enter course: FullStack

Student Details:
Name: Jency
Age: 21
Course: FullStack
