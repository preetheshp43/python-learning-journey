# 2. First-Class Functions and Decorators

## 1. First-Class Functions

In Python, functions are first-class objects.

This means functions can be:
- Assigned to variables.
- Passed as arguments to other functions.
- Returned from other functions.
- Stored in data structures such as lists and dictionaries.

### Assigning a Function to a Variable

```python
def greet():
    print("Hello!")

message = greet
message()
```

Here, `message` refers to the same function as `greet`.

### Passing a Function as an Argument

```python
def greet():
    print("Hello!")

def execute(func):
    func()

execute(greet)
```

A function can receive another function as an argument.

### Returning a Function

```python
def outer():
    def inner():
        print("Inside inner function")

    return inner

result = outer()
result()
```

The outer function returns the inner function without calling it.

### Storing Functions in a List

```python
def add(a, b):
    return a + b

def multiply(a, b):
    return a * b

operations = [add, multiply]

print(operations[0](10, 5))
print(operations[1](10, 5))
```

## 2. What is a Decorator?

A decorator is a function that modifies or extends the behaviour of another function without changing its original code.

Decorators commonly use:
- Functions as arguments.
- Inner functions.
- Returning functions.

### Basic Decorator

```python
def my_decorator(func):
    def wrapper():
        print("Before function execution")
        func()
        print("After function execution")

    return wrapper

def greet():
    print("Hello!")

result = my_decorator(greet)
result()
```

Output:

```text
Before function execution
Hello!
After function execution
```

## 3. Using the `@` Symbol

Python provides a shorter syntax for applying decorators using `@`.

```python
def my_decorator(func):
    def wrapper():
        print("Before execution")
        func()
        print("After execution")

    return wrapper

@my_decorator
def greet():
    print("Hello!")

greet()
```

The following two approaches are equivalent:

```python
@my_decorator
def greet():
    print("Hello!")
```

And:

```python
def greet():
    print("Hello!")

greet = my_decorator(greet)
```

## 4. Decorators with Arguments

A decorator should use `*args` and `**kwargs` when it needs to support functions with different arguments.

```python
def my_decorator(func):
    def wrapper(*args, **kwargs):
        print("Function started")

        result = func(*args, **kwargs)

        print("Function completed")
        return result

    return wrapper

@my_decorator
def add(a, b):
    return a + b

print(add(10, 20))
```

## 5. Practical Example: Execution Time

Decorators can measure how long a function takes to execute.

```python
import time

def calculate_time(func):
    def wrapper(*args, **kwargs):
        start = time.time()

        result = func(*args, **kwargs)

        end = time.time()

        print("Execution time:", end - start)
        return result

    return wrapper

@calculate_time
def calculate():
    total = 0

    for i in range(1000000):
        total += i

    return total

print(calculate())
```

## 6. Preserving Function Metadata

Decorators can change a function's metadata, such as its name and documentation.

Python provides `functools.wraps` to preserve the original function's metadata.

```python
from functools import wraps

def my_decorator(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)

    return wrapper

@my_decorator
def greet():
    """Displays a greeting."""
    print("Hello!")

greet()

print(greet.__name__)
print(greet.__doc__)
```

## 7. Applications of Decorators

- Logging function execution.
- Measuring execution time.
- Authentication and authorization.
- Input validation.
- Caching results.
- Controlling access to functions.

## 8. Common Mistakes

1. Forgetting to return the wrapper function.
2. Calling `func()` instead of returning the wrapper.
3. Not using `*args` and `**kwargs` when supporting different function signatures.
4. Forgetting to return the original function's result.
5. Not using `functools.wraps` when preserving metadata matters.

## 9. Practice Questions

1. What are first-class functions?
2. Can a function be passed as an argument?
3. What is a decorator?
4. What is the purpose of the `@` symbol?
5. Why do decorators use wrapper functions?
6. What is the purpose of `*args` and `**kwargs` in decorators?
7. Why do we use `functools.wraps`?

## 10. Coding Practice

1. Create a decorator that prints a message before and after a function executes.
2. Create a decorator that measures execution time.
3. Create a decorator that supports functions with different arguments.
4. Create a decorator that logs the name of the function being executed.