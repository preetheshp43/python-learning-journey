# 1. Modules and Packages in Python

# 1. Built-in Modules

import math

print("--- Math Module ---")
print("Square root:", math.sqrt(25))
print("Power:", math.pow(2, 3))
print("Pi:", math.pi)


# 2. Import Specific Functions

from math import factorial, ceil

print("\n--- Specific Imports ---")
print("Factorial:", factorial(5))
print("Ceiling:", ceil(4.3))


# 3. Import Using an Alias

import random as rd

print("\n--- Random Module ---")
print("Random number:", rd.randint(1, 100))
print("Random choice:", rd.choice(["Apple", "Banana", "Orange"]))


# 4. Datetime Module

import datetime

print("\n--- Datetime Module ---")
current_date = datetime.datetime.now()
print("Current date and time:", current_date)


# 5. OS Module

import os

print("\n--- OS Module ---")
print("Current directory:", os.getcwd())
print("Files and folders:", os.listdir())


# 6. Creating a Custom Module
# Create a separate file named calculator.py
#
# def add(a, b):
#     return a + b
#
# def subtract(a, b):
#     return a - b
#
# In another file, import it:
#
# import calculator
# print(calculator.add(10, 20))


# 7. if __name__ == "__main__"

def greet():
    print("Hello from the main program!")


if __name__ == "__main__":
    greet()