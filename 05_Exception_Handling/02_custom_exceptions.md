# 2. Custom Exceptions in Python

## 1. What are Custom Exceptions?

Custom exceptions are user-defined exceptions created to handle specific errors in an application.

Python provides built-in exceptions such as `ValueError`, `TypeError`, and `ZeroDivisionError`.

However, sometimes our application needs its own error types.

For example:
- Insufficient bank balance.
- Invalid age.
- Invalid password.
- Product out of stock.

We can create custom exceptions by inheriting from Python's built-in `Exception` class.

## 2. Creating a Custom Exception

Syntax:

```python
class CustomError(Exception):
    pass
```

Here:
- `CustomError` is our custom exception class.
- `Exception` is the parent class.
- `pass` means the class has no additional implementation.

## 3. Raising a Custom Exception

We use the `raise` keyword to trigger our custom exception.

```python
class AgeError(Exception):
    pass


age = 15

if age < 18:
    raise AgeError("Age must be 18 or above")
```

This raises `AgeError` with the given message.

## 4. Handling Custom Exceptions

We can handle custom exceptions using `try` and `except`.

```python
class AgeError(Exception):
    pass


try:
    age = 15

    if age < 18:
        raise AgeError("Not eligible")

except AgeError as error:
    print("Error:", error)
```

Output:

```text
Error: Not eligible
```

## 5. Practical Example: Bank Account

```python
class InsufficientBalanceError(Exception):
    pass


class BankAccount:

    def __init__(self, balance):
        self.balance = balance

    def withdraw(self, amount):
        if amount > self.balance:
            raise InsufficientBalanceError(
                "Insufficient account balance"
            )

        self.balance -= amount
        print("Withdrawal successful")


account = BankAccount(1000)

try:
    account.withdraw(1500)

except InsufficientBalanceError as error:
    print("Error:", error)
```

Output:

```text
Error: Insufficient account balance
```

## 6. Custom Exception with a Constructor

We can define our own constructor to store additional information.

```python
class InvalidMarksError(Exception):

    def __init__(self, marks):
        self.marks = marks
        super().__init__(f"Invalid marks: {marks}")


try:
    marks = 150

    if marks > 100:
        raise InvalidMarksError(marks)

except InvalidMarksError as error:
    print(error)
```

Output:

```text
Invalid marks: 150
```

## 7. Advantages of Custom Exceptions

1. Makes errors meaningful.
2. Improves code readability.
3. Helps identify application-specific problems.
4. Makes error handling more organized.
5. Allows different errors to be handled separately.

## 8. Common Mistakes

- Forgetting to inherit from `Exception`.
- Raising an exception without handling it when recovery is expected.
- Using unclear exception names.
- Creating custom exceptions for errors already represented well by built-in exceptions.

## 9. Practice Questions

1. What is a custom exception?
2. Why do we inherit from the `Exception` class?
3. What is the purpose of `raise`?
4. Can we handle custom exceptions using `try` and `except`?
5. What is the difference between built-in and custom exceptions?

## 10. Mini Challenge

Create a custom exception called `InsufficientBalanceError`.

Create a `BankAccount` class with:
- An initial balance.
- A deposit method.
- A withdrawal method.
- A custom exception when the withdrawal amount exceeds the available balance.

Handle the exception using `try` and `except`.