##.1. class in python,
🦸‍♂️ Superhero OOP Demo

This is a simple Python program demonstrating Object-Oriented Programming (OOP) concepts using a superhero-themed example.

✅ Features Demonstrated

Classes & Objects

Inheritance

Encapsulation (private attributes with getter/setter)

Polymorphism (overriding methods)

🧠 Program Structure
🔹 Superhero (Base Class)

Attributes: name, power, __health (private)

Methods:

display_info(): prints name, power, and health

use_power(): prints a generic power usage message

get_health() / set_health(): safely access and update health

🔹 FlyingSuperhero (Subclass)

Inherits from Superhero

Adds a flight_speed attribute

Overrides use_power() to include flying behavior

🧪 Example Output
Name: Cain, Power: Logic Blast, Health: 100
Cain uses Logic Blast!
Health: 100

---

Name: Cain, Power: Wind Slash, Health: 120
Cain soars through the sky at 300 km/h using Wind Slash!
Health: 120

▶️ How to Run

Make sure you have Python installed (3.x recommended).

Save the code to a file, e.g., superhero.py.

Open a terminal or command prompt.

Run the program:


###.2. polymorphism
🚗✈️🚢 Vehicle Polymorphism in Python

This Python program demonstrates the concept of polymorphism using a base Vehicle class and multiple subclasses (Car, Plane, and Boat) that implement a shared method (move()) in different ways.

✅ Concepts Demonstrated

Classes & Inheritance

Method Overriding

Polymorphism

📄 Program Overview
🔹 Vehicle (Base Class)

Has a generic method: move()

🔹 Car, Plane, Boat (Subclasses)

Inherit from Vehicle

Each overrides the move() method to print a unique action:

Car().move()   # Output: Driving on the road
Plane().move() # Output: Flying in the sky
Boat().move()  # Output: Sailing on the water

▶️ How to Run

Make sure Python is installed (Python 3+).

Save the code in a file named vehicles.py.

Add a test block at the end of the file to see output:

if __name__ == "__main__":
    vehicles = [Car(), Plane(), Boat()]
    for v in vehicles:
        v.move()


Run the script:

python vehicles.py

💡 Why Use This?

This program is a simple way to understand how polymorphism allows different classes to provide specific behavior while sharing the same interface (move() method in this case). It's a core concept in object-oriented programming (OOP).

🔧 You Can Extend It!

Add more vehicle types (e.g., Train, Bike)

Add attributes like speed or capacity

Use input() to choose a vehicle interactively
