# 4. Encapsulation in Python

# 1. Public Members
class Student:
    def __init__(self, name):
        self.name = name

student = Student("Alex")
print("Public:", student.name)


# 2. Protected Members
class Employee:
    def __init__(self, salary):
        self._salary = salary

employee = Employee(30000)
print("Protected:", employee._salary)


# 3. Private Members
class BankAccount:
    def __init__(self, balance):
        self.__balance = balance

    def get_balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print("Deposit successful")
        else:
            print("Invalid deposit amount")

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid withdrawal amount")
        elif amount > self.__balance:
            print("Insufficient balance")
        else:
            self.__balance -= amount
            print("Withdrawal successful")


account = BankAccount(1000)

print("\nInitial Balance:", account.get_balance())

account.deposit(500)
account.withdraw(300)

print("Final Balance:", account.get_balance())


# 4. Name Mangling
print("\nAccessing private data through name mangling:")
print(account._BankAccount__balance)