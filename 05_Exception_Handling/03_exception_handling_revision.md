# Exception Handling — Revision

## 1. Important Keywords

| Keyword | Purpose |
|---|---|
| `try` | Contains code that may raise an exception |
| `except` | Handles an exception |
| `else` | Executes when no exception occurs |
| `finally` | Executes whether an exception occurs or not |
| `raise` | Manually raises an exception |

## 2. Common Exceptions

| Exception | Meaning |
|---|---|
| `ValueError` | Invalid value |
| `TypeError` | Invalid operation or type |
| `ZeroDivisionError` | Division by zero |
| `IndexError` | Invalid index |
| `KeyError` | Dictionary key not found |
| `NameError` | Undefined variable |
| `FileNotFoundError` | File not found |
| `AttributeError` | Attribute not found |

## 3. Built-in vs Custom Exceptions

**Built-in exceptions:** Already provided by Python.

Examples: `ValueError`, `TypeError`, `IndexError`.

**Custom exceptions:** Created by developers for application-specific errors.

Example:

```python
class InsufficientBalanceError(Exception):
    pass
```

## 4. Important Concepts

- Specific exceptions are generally better than catching every exception with `Exception`.
- `else` executes only when the `try` block completes without an exception.
- `finally` is useful for cleanup operations.
- `raise` manually triggers an exception.
- Custom exceptions should generally inherit from `Exception`.

## 5. Output Prediction

### Question 1

```python
try:
    print(10 / 2)

except ZeroDivisionError:
    print("Error")

else:
    print("Success")

finally:
    print("Completed")
```

### Question 2

```python
try:
    number = int("Python")

except ValueError:
    print("Invalid value")

finally:
    print("Program finished")
```

### Question 3

```python
class MyError(Exception):
    pass


try:
    raise MyError("Something went wrong")

except MyError as error:
    print(error)
```

## 6. Coding Practice

1. Create a calculator that handles division by zero and invalid input.
2. Create a custom exception for invalid login credentials.
3. Create a custom exception for insufficient bank balance.
4. Write a program that accepts an integer and handles invalid input.

## Learning Progress

| Topic | Status |
|---|---|
| Exception fundamentals | Studied and documented |
| Multiple exceptions | Studied and documented |
| `else` and `finally` | Studied and documented |
| `raise` | Studied and documented |
| Custom exceptions | Studied and documented |
| Revision exercises | Pending |