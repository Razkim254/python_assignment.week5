# Base class
class Vehicle:
    def move(self):
        print("This vehicle moves in some way.")

# Subclasses with different implementations of move()
class Car(Vehicle):
    def move(self):
        print("Driving on the road")

class Plane(Vehicle):
    def move(self):
        print("Flying in the sky")

class Boat(Vehicle):
    def move(self):
        print("Sailing on the water")
