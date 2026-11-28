# 1. Exception Handling in Python

## 1. What is an Exception?

An exception is an error that occurs during program execution and interrupts the normal flow of the program.

Examples:
- Dividing a number by zero.
- Accessing an invalid list index.
- Converting an invalid string into an integer.
- Opening a file that doesn't exist.

## 2. Types of Errors

### Syntax Errors
Errors caused by incorrect Python syntax.

```python
if 10 > 5
    print("Hello")
```

The colon is missing.

### Runtime Errors (Exceptions)
Errors that occur while the program is running.

```python
result = 10 / 0
```

Output:
`ZeroDivisionError`

### Logical Errors
The program executes but produces an incorrect result.

```python
length = 10
width = 5

area = length + width  # Incorrect logic
```

Correct formula: `length * width`.

## 3. Why Exception Handling?

Exception handling allows us to handle runtime errors without unexpectedly terminating the program.

Python provides:
- `try`
- `except`
- `else`
- `finally`
- `raise`

## 4. try and except

The `try` block contains code that might cause an exception.

The `except` block handles the exception.

```python
try:
    result = 10 / 0

except ZeroDivisionError:
    print("Cannot divide by zero")
```

Output:
```text
Cannot divide by zero
```

## 5. Handling Multiple Exceptions

We can use multiple `except` blocks to handle different exceptions.

```python
try:
    number = int(input("Enter a number: "))
    result = 100 / number
    print(result)

except ValueError:
    print("Please enter a valid integer")

except ZeroDivisionError:
    print("Cannot divide by zero")
```

## 6. Using a General Exception

We can use `Exception` to catch most standard runtime exceptions.

```python
try:
    number = int("hello")

except Exception as error:
    print("Error:", error)
```

Using specific exceptions is generally better because it makes error handling more precise.

## 7. else Block

The `else` block executes only when no exception occurs in the `try` block.

```python
try:
    number = int("100")

except ValueError:
    print("Invalid input")

else:
    print("Conversion successful:", number)
```

## 8. finally Block

The `finally` block executes whether an exception occurs or not.

It is commonly used for cleanup operations.

```python
try:
    print("Executing try block")
    result = 10 / 2

except ZeroDivisionError:
    print("Division error")

finally:
    print("Finally block executed")
```

## 9. raise Keyword

The `raise` keyword is used to manually raise an exception.

```python
age = 15

if age < 18:
    raise ValueError("Age must be 18 or above")

print("Eligible")
```

The exception stops normal execution unless handled.

## 10. Common Built-in Exceptions

| Exception | Meaning |
|---|---|
| ZeroDivisionError | Division by zero |
| ValueError | Invalid value |
| TypeError | Invalid operation between types |
| IndexError | Invalid sequence index |
| KeyError | Dictionary key not found |
| NameError | Variable not defined |
| FileNotFoundError | File does not exist |
| AttributeError | Attribute does not exist |

## 11. Common Mistakes

1. Using a general `Exception` when a specific exception is appropriate.
2. Writing code that might fail outside the `try` block.
3. Forgetting that `else` runs only when no exception occurs.
4. Assuming `finally` runs only when an exception occurs.
5. Using `raise` incorrectly.

## 12. Practice Questions

1. What is an exception?
2. What is the difference between syntax errors and runtime errors?
3. What is the purpose of `try` and `except`?
4. When does the `else` block execute?
5. Why do we use `finally`?
6. What is the purpose of `raise`?

## 13. Mini Challenge

Create a calculator that:

- Accepts two numbers.
- Performs division.
- Handles invalid input using `ValueError`.
- Handles division by zero using `ZeroDivisionError`.
- Uses `else` to display the result when successful.
- Uses `finally` to print `"Calculator operation completed."`