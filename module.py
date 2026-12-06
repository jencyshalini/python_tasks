import math
import random
import datetime

def math_operations():
  num=int(input("Enter the number:"))
  print("Sqrt value:",math.sqrt(num))
  print("Fact value:",math.factorial(num))
  print("Floor value:",math.floor(num/2))
  print("Ceil value:",math.ceil(num/2))

def random_numbers():
  r=random.randint(1,50)
  while True:
    num=(int(input("Guess the number:")))
    if num>=r:
      print("Too High")
    elif num<=r:
      print("Too Low")
    else:
      print("Correct!!")
      break

def date_time():
  dob = input("Enter DOB (DD-MM-YYYY): ")
  dob = datetime.datetime.strptime(dob, "%d-%m-%Y")
  today = datetime.datetime.now()
  age = today.year - dob.year
  if today.month < dob.month or (today.month == dob.month and today.day < dob.day):
      age -= 1
  print("Date of Birth:", dob.strftime("%d-%m-%Y"))
  print("Age:", age, "years")

math_operations()
random_numbers()
date_time()

// Output
Enter the number:4
Sqrt value: 2.0
Fact value: 24
Floor value: 2
Ceil value: 2

Guess the number:34
Too Low
Guess the number:56
Too High
Guess the number:45
Too High
Guess the number:38
Too Low
Guess the number:39
Too Low
Guess the number:42
Correct!!

Enter DOB (DD-MM-YYYY): 22-04-2005
Date of Birth: 22-04-2005
Age: 21 years


