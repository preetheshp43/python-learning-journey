# 5. Abstraction in Python

## 1. What is Abstraction?

Abstraction is an OOP concept that hides implementation details and exposes only the essential features to the user.

It focuses on **what an object does rather than how it does it**.

**Real-world example:**

When we use an ATM, we enter an amount and withdraw money. We don't need to understand the internal banking process.

## 2. Abstract Classes

Python provides the `abc` module to implement abstraction.

An abstract class:
- Cannot normally be instantiated directly.
- Can contain abstract and normal methods.
- Defines methods that child classes must implement.

Syntax:

```python
from abc import ABC, abstractmethod

class ClassName(ABC):

    @abstractmethod
    def method_name(self):
        pass
```

## 3. Abstract Methods

An abstract method is a method declared in an abstract class without providing its complete implementation.

Child classes must implement all inherited abstract methods before they can be instantiated.

Example:

```python
from abc import ABC, abstractmethod

class Animal(ABC):

    @abstractmethod
    def sound(self):
        pass


class Dog(Animal):

    def sound(self):
        print("Dog barks")


dog = Dog()
dog.sound()
```

Output:

```text
Dog barks
```

## 4. Normal Methods Inside Abstract Classes

An abstract class can also contain normal methods with complete implementations.

```python
from abc import ABC, abstractmethod

class Vehicle(ABC):

    @abstractmethod
    def start(self):
        pass

    def stop(self):
        print("Vehicle stopped")


class Car(Vehicle):

    def start(self):
        print("Car started")


car = Car()
car.start()
car.stop()
```

Output:

```text
Car started
Vehicle stopped
```

## 5. Advantages of Abstraction

1. Hides unnecessary implementation details.
2. Reduces complexity.
3. Provides a common structure for child classes.
4. Improves code organization.
5. Makes large applications easier to maintain.

## 6. Encapsulation vs Abstraction

| Encapsulation | Abstraction |
|---|---|
| Combines data and methods into a class and controls access. | Hides implementation details and exposes essential features. |
| Focuses on controlling access to internal data. | Focuses on simplifying usage. |
| Uses naming conventions, methods, and properties. | Often uses abstract classes and methods. |

## 7. Common Mistakes

- Trying to create an object directly from an abstract class that still has abstract methods.
- Forgetting to implement an inherited abstract method.
- Forgetting to import `ABC` and `abstractmethod`.
- Thinking abstract classes cannot contain normal methods.

## 8. Practice Questions

1. What is abstraction?
2. What is an abstract class?
3. What is an abstract method?
4. Why do we use the `abc` module?
5. Can an abstract class contain normal methods?

## 9. Mini Challenge

Create an abstract class called `Payment`:

- Declare an abstract method called `pay()`.
- Create two child classes: `CreditCardPayment` and `UPIPayment`.
- Implement `pay()` differently in each child class.
- Create objects and call their methods.