class Animal:
    def move(self):
        pass

class Vehicle:
    def move(self):
        pass

# Animal subclasses
class Dog(Animal):
    def move(self):
        return "Running 🐕"

class Fish(Animal):
    def move(self):
        return "Swimming 🐠"

class Bird(Animal):
    def move(self):
        return "Flying 🐦"

class Snake(Animal):
    def move(self):
        return "Slithering 🐍"

# Vehicle subclasses
class Car(Vehicle):
    def move(self):
        return "Driving 🚗"

class Plane(Vehicle):
    def move(self):
        return "Flying ✈️"

class Boat(Vehicle):
    def move(self):
        return "Sailing ⛵"

class Bicycle(Vehicle):
    def move(self):
        return "Pedaling 🚲"

# Demonstration function
def demonstrate_movement(objects):
    for obj in objects:
        print(f"{obj.__class__.__name__}: {obj.move()}")

# Create instances of our classes
animals = [Dog(), Fish(), Bird(), Snake()]
vehicles = [Car(), Plane(), Boat(), Bicycle()]

print("Animal Movements:")
demonstrate_movement(animals)

print("\nVehicle Movements:")
demonstrate_movement(vehicles)

# Bonus: Mix animals and vehicles together
all_objects = animals + vehicles
print("\nAll Objects Moving:")
demonstrate_movement(all_objects)