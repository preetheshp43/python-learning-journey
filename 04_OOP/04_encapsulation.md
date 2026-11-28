# 4. Encapsulation in Python

## 1. What is Encapsulation?

Encapsulation is an OOP concept that combines data (attributes) and methods into a single unit (class).

It also helps control how the data inside an object is accessed or modified.

**Example:** A bank account stores its balance and provides methods to deposit or withdraw money instead of allowing uncontrolled changes.

## 2. Access Modifiers in Python

Python uses naming conventions to indicate how attributes and methods should be accessed.

### Public Members

Public members can be accessed from anywhere.

```python
class Student:
    def __init__(self):
        self.name = "Alex"

student = Student()
print(student.name)
```

Output:
```text
Alex
```

### Protected Members

A single underscore (`_`) indicates that a member is intended for internal use within a class and its subclasses.

It is a convention, not strict access restriction.

```python
class Student:
    def __init__(self):
        self._marks = 85

student = Student()
print(student._marks)
```

Output:
```text
85
```

### Private Members

A double underscore (`__`) triggers name mangling. It makes direct access using the original attribute name difficult, but does not make the attribute completely inaccessible.

```python
class Student:
    def __init__(self):
        self.__marks = 90

student = Student()

# print(student.__marks)  # AttributeError
```

Python internally changes the attribute name to `_Student__marks`.

## 3. Accessing Private Data Through Methods

We can provide public methods to access or modify private attributes.

```python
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
            print("Invalid amount")


account = BankAccount(1000)

print("Balance:", account.get_balance())

account.deposit(500)

print("Updated Balance:", account.get_balance())
```

Output:
```text
Balance: 1000
Deposit successful
Updated Balance: 1500
```

## 4. Advantages of Encapsulation

1. **Data protection:** Helps prevent accidental modification of internal data.
2. **Controlled access:** Allows access through defined methods.
3. **Maintainability:** Internal implementation can change without changing how other code uses the class.
4. **Validation:** Methods can validate values before updating attributes.
5. **Organization:** Keeps related data and methods together.

## 5. Common Mistakes

- Assuming `__attribute` makes data completely inaccessible.
- Confusing `_attribute` with a strictly protected member.
- Modifying internal data directly instead of using the intended methods.
- Forgetting to validate values before changing important data.

## 6. Practice Questions

1. What is encapsulation?
2. What is the difference between public, protected, and private members?
3. What is name mangling?
4. Why do we use getter and setter methods?
5. How does encapsulation help protect a bank account's balance?

## 7. Mini Challenge

Create a `BankAccount` class with:

- A private attribute `__balance`.
- A constructor that accepts the initial balance.
- A `deposit()` method.
- A `withdraw()` method that checks whether sufficient balance is available.
- A `get_balance()` method.

Test the class with multiple deposits and withdrawals.