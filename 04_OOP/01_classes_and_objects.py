# 1. Classes and Objects in Python


# 1. Basic Class and Object

class Student:
    name = "Alex"
    age = 21

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)


s1 = Student()

print("--- Basic Class and Object ---")
s1.display()


# 2. Constructor (__init__)

class StudentDetails:
    def __init__(self, name, age, course):
        self.name = name
        self.age = age
        self.course = course

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)
        print("Course:", self.course)


s1 = StudentDetails("Alex", 21, "AIML")
s2 = StudentDetails("Sam", 22, "CSE")

print("\n--- Constructor ---")
s1.display()
print()
s2.display()


# 3. Instance Variables

class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary


e1 = Employee("John", 30000)
e2 = Employee("David", 40000)

print("\n--- Instance Variables ---")
print(e1.name, e1.salary)
print(e2.name, e2.salary)


# 4. Class Variables

class College:
    college_name = "ABC College"

    def __init__(self, student_name):
        self.student_name = student_name


s1 = College("Alex")
s2 = College("Sam")

print("\n--- Class Variables ---")
print(s1.college_name)
print(s2.college_name)
print(s1.student_name)
print(s2.student_name)


# 5. Instance Method

class Calculator:
    def add(self, a, b):
        return a + b

    def multiply(self, a, b):
        return a * b


calc = Calculator()

print("\n--- Instance Methods ---")
print("Addition:", calc.add(10, 20))
print("Multiplication:", calc.multiply(5, 4))


# 6. Real-World Example: Bank Account

class BankAccount:
    def __init__(self, holder, balance):
        self.holder = holder
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def display_balance(self):
        print("Account Holder:", self.holder)
        print("Balance:", self.balance)


account = BankAccount("Alex", 5000)

print("\n--- Bank Account ---")
account.deposit(2000)
account.display_balance()