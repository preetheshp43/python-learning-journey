# 2. Custom Exceptions in Python

# 1. Basic Custom Exception
class AgeError(Exception):
    pass


try:
    age = 15

    if age < 18:
        raise AgeError("Age must be 18 or above")

except AgeError as error:
    print("Error:", error)


# 2. Custom Exception with a Constructor
class InvalidMarksError(Exception):

    def __init__(self, marks):
        self.marks = marks
        super().__init__(f"Invalid marks: {marks}")


try:
    marks = 150

    if marks > 100:
        raise InvalidMarksError(marks)

except InvalidMarksError as error:
    print("Error:", error)


# 3. Practical Example: Bank Account
class InsufficientBalanceError(Exception):
    pass


class BankAccount:

    def __init__(self, balance):
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")

        self.balance += amount
        print("Deposit successful")

    def withdraw(self, amount):
        if amount > self.balance:
            raise InsufficientBalanceError(
                "Insufficient account balance"
            )

        self.balance -= amount
        print("Withdrawal successful")

    def display_balance(self):
        print("Current balance:", self.balance)


account = BankAccount(1000)

try:
    account.deposit(500)
    account.withdraw(200)
    account.withdraw(2000)

except InsufficientBalanceError as error:
    print("Error:", error)

except ValueError as error:
    print("Error:", error)

finally:
    account.display_balance()
    print("Bank transaction completed")