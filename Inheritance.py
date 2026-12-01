class Vehicle:
  def __init__(self):
    self.brand=input("Enter the brand:")
    self.model=input("Enter the model:")
  
  def display(self):
    print("Brand:",self.brand)
    print("Model:",self.model)

class Car(Vehicle):
  def __init__(self):
    super().__init__()
    self.fuel_type=input("Enter the fuel type:")
    self.seat=input("Enter the seat:")
  
  def display(self):
    super().display()
    print("Fuel Type:",self.fuel_type)
    print("Seat:",self.seat)

class Bike(Vehicle):
  def __init__(self):
    super().__init__()
    self.engine_capacity=input("Enter the engine capacity:")
    self.mileage=input("Enter the mileage:")
  
  def display(self):
    super().display()
    print("Engine Capacity:",self.engine_capacity)
    print("Mileage:",self.mileage)

print("\nEnter your Car Details")
car=Car()
print("\nCar Details")
car.display()
print("\nEnter your Bike Details")
bike=Bike()
print("\nBike Details")
bike.display()

# Output
Enter your Car Details
Enter the brand:BMW
Enter the model:M300
Enter the fuel type:Petrol
Enter the seat:5

Car Details
Brand: BMW
Model: M300
Fuel Type: Petrol
Seat: 5

Enter your Bike Details
Enter the brand:Yamaha
Enter the model:RX100
Enter the engine capacity:98 cc
Enter the mileage:45 kmpl

Bike Details
Brand: Yamaha
Model: RX100
Engine Capacity: 98 cc
Mileage: 45 kmpl

