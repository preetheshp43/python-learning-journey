# 2. First-Class Functions and Decorators


# 1. Assigning a Function to a Variable

def greet():
    print("Hello!")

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


# 4. Storing Functions in a List

def add(a, b):
    return a + b

def multiply(a, b):
    return a * b

operations = [add, multiply]

print("Addition:", operations[0](10, 5))
print("Multiplication:", operations[1](10, 5))


# 5. Basic Decorator

def my_decorator(func):
    def wrapper():
        print("\nBefore function execution")
        func()
        print("After function execution")

    return wrapper

@my_decorator
def welcome():
    print("Welcome to Python!")

welcome()


# 6. Decorator with Arguments

def decorator(func):
    def wrapper(*args, **kwargs):
        print("\nFunction started")

        result = func(*args, **kwargs)

        print("Function completed")
        return result

    return wrapper

@decorator
def add_numbers(a, b):
    return a + b

print("Addition:", add_numbers(10, 20))


# 7. Decorator for Multiple Functions

def smart_decorator(func):
    def wrapper(*args, **kwargs):
        print("\nExecuting:", func.__name__)
        return func(*args, **kwargs)

    return wrapper

@smart_decorator
def subtract(a, b):
    return a - b

@smart_decorator
def divide(a, b):
    return a / b

print("Subtraction:", subtract(20, 5))
print("Division:", divide(20, 5))


# 8. Measuring Execution Time

import time

def calculate_time(func):
    def wrapper(*args, **kwargs):
        start = time.time()

        result = func(*args, **kwargs)

        end = time.time()

        print("Execution time:", end - start, "seconds")
        return result

    return wrapper

@calculate_time
def calculate():
    total = 0

    for i in range(1000000):
        total += i

    return total

print("\nTotal:", calculate())


# 9. Preserving Function Metadata

from functools import wraps

def preserve_metadata(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print("\nFunction is running")
        return func(*args, **kwargs)

    return wrapper

@preserve_metadata
def greeting():
    """Displays a greeting message."""
    print("Hello!")

greeting()

print("Function name:", greeting.__name__)
print("Documentation:", greeting.__doc__)