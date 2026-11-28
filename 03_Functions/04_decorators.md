# Decorators in Python

## 1. What Are Decorators?

A decorator is a function that modifies or extends the behaviour of another function without changing its original code.

Decorators are built using **first-class functions, nested functions, and closures**.

For example, imagine we have a function that performs addition. We want to print a message before and after it executes.

Instead of modifying the original function, we can use a decorator.

## 2. Basic Decorator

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

**Output:**
```text
Before function execution
Hello!
After function execution
```

### Explanation

1. `my_decorator()` accepts another function as an argument.
2. `wrapper()` is an inner function.
3. `func()` executes the original function.
4. `return wrapper` returns the modified function.
5. `result()` executes the wrapper.

The original `greet()` function remains unchanged.

## 3. Using the @ Syntax

Python provides a simpler way to apply decorators using `@`.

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

**Output:**
```text
Before execution
Hello!
After execution
```

This:

```python
@my_decorator
def greet():
    print("Hello!")
```

Is equivalent to:

```python
def greet():
    print("Hello!")

greet = my_decorator(greet)
```

The `@` syntax applies the decorator to the function.

## 4. Decorators with Arguments

What if the original function accepts parameters?

We can use `*args` and `**kwargs` inside the wrapper.

```python
def my_decorator(func):
    def wrapper(*args, **kwargs):
        print("Function is starting")
        result = func(*args, **kwargs)
        print("Function is completed")
        return result

    return wrapper


@my_decorator
def add(a, b):
    return a + b


print("Result:", add(10, 20))
```

**Output:**
```text
Function is starting
Function is completed
Result: 30
```

### Explanation

- `*args` accepts positional arguments.
- `**kwargs` accepts keyword arguments.
- `func(*args, **kwargs)` passes them to the original function.
- `return result` preserves the original function's return value.

This makes the decorator flexible enough to work with functions having different parameters.

## 5. Practical Example: Execution Time

Decorators are commonly used to measure how long a function takes to execute.

```python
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


print("Total:", calculate())
```

The decorator measures the time taken by `calculate()` without modifying its original logic.

## 6. Using functools.wraps

A decorator can change the metadata of the original function, such as its name and documentation.

Python provides `functools.wraps` to preserve this metadata.

```python
from functools import wraps

def my_decorator(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print("Executing function")
        return func(*args, **kwargs)

    return wrapper


@my_decorator
def greet():
    """This function displays a greeting."""
    print("Hello!")


greet()

print(greet.__name__)
print(greet.__doc__)
```

**Output:**
```text
Executing function
Hello!
greet
This function displays a greeting.
```

## 7. Real-World Applications

Decorators are useful for:

- Logging function execution.
- Measuring execution time.
- Authentication and authorization.
- Input validation.
- Caching results.
- Managing access to functions.

For example, web frameworks use decorators to connect functions with application routes.

## 8. Common Mistakes

### Mistake 1: Forgetting to return the wrapper

Incorrect:
```python
def decorator(func):
    def wrapper():
        func()
```

Correct:
```python
def decorator(func):
    def wrapper():
        func()

    return wrapper
```

### Mistake 2: Forgetting to return the original result

If the original function returns a value, the wrapper should return it too.

```python
def decorator(func):
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)

    return wrapper
```

### Mistake 3: Not using `*args` and `**kwargs`

A wrapper without parameters cannot directly handle arbitrary arguments passed to the decorated function.

## 9. Practice Questions

1. Create a decorator that prints a message before and after function execution.
2. Create a decorator that works with a function accepting two arguments.
3. Create a decorator that checks whether a function's result is positive.
4. Create a decorator that measures execution time.
5. Create a decorator that prints the name of the function being executed.

## Key Takeaway

A decorator takes a function, adds extra behaviour, and returns a modified function without changing the original function's code.