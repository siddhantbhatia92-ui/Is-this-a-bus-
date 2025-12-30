#Write a Python program to implement Inheritance by creating a Parent Class Vehicle with a constructor that has details like name, maximum speed, and mileage. 
# Then, create a Child Class Bus that inherits Class Vehicle. 
# Finally, showcase Inheritance to display the details of the Vehicle Bus named - School Volvo.
class Vehicle:
    def __init__(self,name,max_speed,mileage):
        self.name=name
        self.max_speed=max_speed
        self.mileage=mileage
    def display(self):
        print("My name is", self.name)
        print("My max speed is", self.max_speed)
        print("My mileage is", self.mileage)
class bus(Vehicle):
    pass
School_Volvo=bus("School Volvo", 100, 200)
School_Volvo.display()
