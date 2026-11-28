# 5. Abstraction in Python

from abc import ABC, abstractmethod


# 1. Abstract Class and Abstract Method
class Animal(ABC):

    @abstractmethod
    def sound(self):
        pass


class Dog(Animal):

    def sound(self):
        print("Dog barks")


class Cat(Animal):

    def sound(self):
        print("Cat meows")


dog = Dog()
cat = Cat()

dog.sound()
cat.sound()


# 2. Normal Method Inside Abstract Class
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


# 3. Practical Example: Payment System
class Payment(ABC):

    @abstractmethod
    def pay(self, amount):
        pass


class CreditCardPayment(Payment):

    def pay(self, amount):
        print("Paid", amount, "using Credit Card")


class UPIPayment(Payment):

    def pay(self, amount):
        print("Paid", amount, "using UPI")


credit_card = CreditCardPayment()
upi = UPIPayment()

credit_card.pay(1500)
upi.pay(500)