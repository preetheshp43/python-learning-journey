# 3. Polymorphism in Python

# 1. Method Overriding
class Animal:
    def sound(self):
        print("Animals make sounds")


class Dog(Animal):
    def sound(self):
        print("Dog barks")


class Cat(Animal):
    def sound(self):
        print("Cat meows")


dog = Dog()
cat = Cat()

dog.sound()
cat.sound()


# 2. Polymorphism with a Common Function
class Car:
    def move(self):
        print("Car is driving")


class Boat:
    def move(self):
        print("Boat is sailing")


class Plane:
    def move(self):
        print("Plane is flying")


def start_movement(vehicle):
    vehicle.move()


car = Car()
boat = Boat()
plane = Plane()

start_movement(car)
start_movement(boat)
start_movement(plane)


# 3. Duck Typing
class Laptop:
    def start(self):
        print("Laptop is starting")


class Mobile:
    def start(self):
        print("Mobile is starting")


def start_device(device):
    device.start()


laptop = Laptop()
mobile = Mobile()

start_device(laptop)
start_device(mobile)


# 4. Operator Overloading
class Number:
    def __init__(self, value):
        self.value = value

    def __add__(self, other):
        return self.value + other.value


num1 = Number(10)
num2 = Number(20)

print("Addition:", num1 + num2)


# 5. Polymorphism with Built-in Functions
print(len("Python"))
print(len([10, 20, 30]))
print(len({"name": "Alex", "age": 21}))