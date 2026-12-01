class Student:
  def __init__(self):
    self.__name=input("Enter your name:")
    self.__marks=int(input("Enter your marks:"))

  def update_marks(self):
    self.__marks=int(input("Enter the updated marks:"))
    print("Name:",self.__name)
    print("Updated Marks:",self.__marks)
 
  def display(self):
    print("Name:",self.__name)
    print("Marks:",self.__marks)

stu=Student()
stu.display()
stu.update_marks()
stu.__marks=97
stu.display()

# output
Enter your name:Jessy
Enter your marks:87
Name: Jessy
Marks: 87
Enter the updated marks:98
Name: Jessy
Updated Marks: 98
Name: Jessy
Marks: 98
