# 3. First-Class Functions

# 1. Assigning a Function to a Variable

def greet():
    print("Hello, welcome to Python!")

message = greet
message()


# 2. Passing a Function as an Argument

def say_hello():
    print("Hello!")

def execute(func):
    func()

execute(say_hello)


# 3. Returning a Function

def outer():
    def inner():
        print("Inside inner function")

    return inner

result = outer()
result()


# 4. Functions Inside a List

def add(a, b):
    return a + b

def multiply(a, b):
    return a * b

def subtract(a, b):
    return a - b

operations = [add, multiply, subtract]

print("\n--- Functions in a List ---")
print("Addition:", operations[0](10, 5))
print("Multiplication:", operations[1](10, 5))
print("Subtraction:", operations[2](10, 5))


# 5. Mini Challenge — Flexible Calculator

def calculator(a, b, operation):
    return operation(a, b)

def addition(a, b):
    return a + b

def division(a, b):
    return a / b

print("\n--- Flexible Calculator ---")
print(calculator(20, 10, addition))
print(calculator(20, 10, division))