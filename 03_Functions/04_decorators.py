# 4. Decorators in Python

# 1. Basic Decorator

def my_decorator(func):
    def wrapper():
        print("Before function execution")
        func()
        print("After function execution")

    return wrapper


@my_decorator
def greet():
    print("Hello!")


greet()


# 2. Decorator with Arguments

def decorator(func):
    def wrapper(*args, **kwargs):
        print("\nFunction started")

        result = func(*args, **kwargs)

        print("Function completed")
        return result

    return wrapper


@decorator
def add(a, b):
    return a + b


print("Addition:", add(10, 20))


# 3. Decorator with Multiple Functions

def smart_decorator(func):
    def wrapper(*args, **kwargs):
        print("\nExecuting:", func.__name__)
        return func(*args, **kwargs)

    return wrapper


@smart_decorator
def multiply(a, b):
    return a * b


@smart_decorator
def subtract(a, b):
    return a - b


print("Multiplication:", multiply(5, 4))
print("Subtraction:", subtract(10, 3))


# 4. Execution Time Decorator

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


# 5. Using functools.wraps

from functools import wraps

def preserve_metadata(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print("\nFunction is running")
        return func(*args, **kwargs)

    return wrapper


@preserve_metadata
def welcome():
    """Displays a welcome message."""
    print("Welcome to Python!")


welcome()

print("Function name:", welcome.__name__)
print("Documentation:", welcome.__doc__)