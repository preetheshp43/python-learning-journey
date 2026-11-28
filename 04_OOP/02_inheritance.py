# 2. Inheritance in Python


# 1. Single Inheritance

class Animal:
    def eat(self):
        print("Animal is eating")


class Dog(Animal):
    def bark(self):
        print("Dog is barking")


print("--- Single Inheritance ---")

d = Dog()
d.eat()
d.bark()


# 2. Multiple Inheritance

class Father:
    def skills1(self):
        print("Gardening")


class Mother:
    def skills2(self):
        print("Cooking")


class Child(Father, Mother):
    def skills3(self):
        print("Programming")


print("\n--- Multiple Inheritance ---")

c = Child()
c.skills1()
c.skills2()
c.skills3()


# 3. Multilevel Inheritance

class Grandparent:
    def display1(self):
        print("Grandparent")


class Parent(Grandparent):
    def display2(self):
        print("Parent")


class Grandchild(Parent):
    def display3(self):
        print("Grandchild")


print("\n--- Multilevel Inheritance ---")

g = Grandchild()
g.display1()
g.display2()
g.display3()


# 4. Hierarchical Inheritance

class Vehicle:
    def start(self):
        print("Vehicle started")


class Car(Vehicle):
    def drive(self):
        print("Car is driving")


class Bike(Vehicle):
    def ride(self):
        print("Bike is riding")


print("\n--- Hierarchical Inheritance ---")

car = Car()
bike = Bike()

car.start()
car.drive()

bike.start()
bike.ride()


# 5. Hybrid Inheritance

class A:
    def display(self):
        print("Class A")


class B(A):
    pass


class C(A):
    pass


class D(B, C):
    pass


print("\n--- Hybrid Inheritance ---")

obj = D()
obj.display()


# 6. Method Overriding

class ParentClass:
    def show(self):
        print("Parent method")


class ChildClass(ParentClass):
    def show(self):
        print("Child method")


print("\n--- Method Overriding ---")

obj = ChildClass()
obj.show()


# 7. super() Function

class Person:
    def __init__(self, name):
        self.name = name
        print("Parent constructor executed")


class Student(Person):
    def __init__(self, name, course):
        super().__init__(name)
        self.course = course
        print("Child constructor executed")

    def display(self):
        print("Name:", self.name)
        print("Course:", self.course)


print("\n--- super() Function ---")

s = Student("Alex", "AIML")
s.display()


# 8. Method Resolution Order (MRO)

class X:
    pass


class Y(X):
    pass


class Z(X):
    pass


class W(Y, Z):
    pass


print("\n--- Method Resolution Order ---")
print(W.mro())