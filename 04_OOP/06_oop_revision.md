# Object-Oriented Programming — Revision

## 1. Classes and Objects

**Class:** A blueprint used to create objects.

**Object:** An instance of a class.

Important concepts:
- `class` — defines a class.
- `__init__()` — constructor, called when an object is created.
- `self` — refers to the current object.
- Instance variables — belong to individual objects.
- Class variables — shared by instances of the class.

Example:

```python
class Student:
    college = "ABC College"

    def __init__(self, name):
        self.name = name

    def display(self):
        print(self.name, self.college)


s1 = Student("Alex")
s1.display()
```

## 2. Inheritance

Inheritance allows a child class to acquire attributes and methods from a parent class.

Important concepts:
- Parent class
- Child class
- Single inheritance
- Multiple inheritance
- Multilevel inheritance
- Hierarchical inheritance
- Method overriding
- `super()` — accesses parent-class functionality.
- MRO — Method Resolution Order.

Example:

```python
class Animal:
    def sound(self):
        print("Animal makes a sound")


class Dog(Animal):
    def sound(self):
        print("Dog barks")


dog = Dog()
dog.sound()
```

## 3. Polymorphism

Polymorphism means one interface can represent different behaviours depending on the object.

Important concepts:
- Method overriding
- Duck typing
- Operator overloading
- Common functions working with different objects.

Example:

```python
class Dog:
    def sound(self):
        print("Bark")


class Cat:
    def sound(self):
        print("Meow")


def make_sound(animal):
    animal.sound()


make_sound(Dog())
make_sound(Cat())
```

## 4. Encapsulation

Encapsulation combines data and methods inside a class and controls how internal data is accessed or modified.

Access conventions:
- `name` — public.
- `_name` — protected convention.
- `__name` — private-style attribute using name mangling.

Important concepts:
- Getter methods
- Setter methods
- Name mangling
- Data validation

Example:

```python
class BankAccount:
    def __init__(self, balance):
        self.__balance = balance

    def get_balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount


account = BankAccount(1000)
account.deposit(500)
print(account.get_balance())
```

## 5. Abstraction

Abstraction hides implementation details and exposes essential functionality.

Important concepts:
- `ABC`
- `@abstractmethod`
- Abstract classes
- Abstract methods
- Concrete child classes

Example:

```python
from abc import ABC, abstractmethod


class Payment(ABC):

    @abstractmethod
    def pay(self, amount):
        pass


class UPI(Payment):

    def pay(self, amount):
        print("Paid using UPI:", amount)


payment = UPI()
payment.pay(500)
```

---

# OOP Practice Questions

Try answering these without looking at the notes.

### Part 1: Conceptual Questions

1. What is the difference between a class and an object?
2. What is the purpose of `self`?
3. What is the difference between instance variables and class variables?
4. What is inheritance? Name its types.
5. What is the difference between method overriding and polymorphism?
6. What is the purpose of `super()`?
7. What is MRO?
8. What is encapsulation?
9. What is name mangling?
10. What is abstraction?
11. Why do we use `ABC` and `@abstractmethod`?
12. Can an abstract class contain normal methods?

### Part 2: Predict the Output

**Question 1**

```python
class Parent:
    def show(self):
        print("Parent")


class Child(Parent):
    def show(self):
        print("Child")


obj = Child()
obj.show()
```

What is the output?

**Question 2**

```python
class Student:
    college = "ABC College"

    def __init__(self, name):
        self.name = name


s1 = Student("Alex")
s2 = Student("Sam")

s1.college = "XYZ College"

print(s1.college)
print(s2.college)
```

What is the output?

**Question 3**

```python
class Parent:
    def display(self):
        print("Parent method")


class Child(Parent):
    def display(self):
        super().display()
        print("Child method")


obj = Child()
obj.display()
```

What is the output?

### Part 3: Coding Challenges

1. Create a `Person` class and a `Student` child class. Display the student's name and course.
2. Create `Dog` and `Cat` classes with a common `sound()` method. Use one function to call both.
3. Create a `BankAccount` class with a private balance, deposit, withdrawal, and balance-checking methods.
4. Create an abstract `Shape` class with an abstract `area()` method. Implement it in `Rectangle` and `Circle`.

---

## Learning Progress

| Topic | Documentation |
|---|---|
| Classes and Objects | Studied and documented |
| Inheritance | Studied and documented |
| Polymorphism | Studied and documented |
| Encapsulation | Studied and documented |
| Abstraction | Studied and documented |
| OOP Revision | Practice pending |

**Goal:** Understand the concepts, predict outputs correctly, and implement the coding challenges independently.