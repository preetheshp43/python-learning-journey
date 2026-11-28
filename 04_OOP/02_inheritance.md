# Inheritance in Python

## 1. What Is Inheritance?

Inheritance is an OOP concept that allows one class to acquire the properties and methods of another class.

It helps us reuse existing code instead of writing the same code repeatedly.

### Important Terminology

- **Parent Class:** The class whose properties and methods are inherited.
- **Child Class:** The class that inherits from the parent class.

Example:

```python
class Parent:
    def display(self):
        print("This is the parent class")


class Child(Parent):
    pass


obj = Child()
obj.display()
```

**Output:**
```text
This is the parent class
```

Here:
- `Parent` is the parent class.
- `Child` is the child class.
- `Child` inherits the `display()` method.

## 2. Why Do We Use Inheritance?

Inheritance provides:

1. Code reusability.
2. Reduced code duplication.
3. Easier maintenance.
4. Better organization of related classes.
5. Support for method overriding and polymorphism.

## 3. Types of Inheritance

Python supports five commonly discussed types of inheritance:

1. Single Inheritance
2. Multiple Inheritance
3. Multilevel Inheritance
4. Hierarchical Inheritance
5. Hybrid Inheritance

### 3.1 Single Inheritance

A child class inherits from one parent class.

```python
class Animal:
    def eat(self):
        print("Animal is eating")


class Dog(Animal):
    def bark(self):
        print("Dog is barking")


d = Dog()

d.eat()
d.bark()
```

**Output:**
```text
Animal is eating
Dog is barking
```

### 3.2 Multiple Inheritance

A child class inherits from more than one parent class.

```python
class Father:
    def skills1(self):
        print("Gardening")


class Mother:
    def skills2(self):
        print("Cooking")


class Child(Father, Mother):
    def skills3(self):
        print("Programming")


c = Child()

c.skills1()
c.skills2()
c.skills3()
```

**Output:**
```text
Gardening
Cooking
Programming
```

The child class can access methods from both parent classes.

### 3.3 Multilevel Inheritance

A class inherits from another child class, forming a chain.

```python
class Grandparent:
    def display1(self):
        print("Grandparent")


class Parent(Grandparent):
    def display2(self):
        print("Parent")


class Child(Parent):
    def display3(self):
        print("Child")


c = Child()

c.display1()
c.display2()
c.display3()
```

**Output:**
```text
Grandparent
Parent
Child
```

### 3.4 Hierarchical Inheritance

Multiple child classes inherit from the same parent class.

```python
class Animal:
    def eat(self):
        print("Eating")


class Dog(Animal):
    def bark(self):
        print("Barking")


class Cat(Animal):
    def meow(self):
        print("Meowing")


d = Dog()
c = Cat()

d.eat()
d.bark()

c.eat()
c.meow()
```

**Output:**
```text
Eating
Barking
Eating
Meowing
```

### 3.5 Hybrid Inheritance

Hybrid inheritance combines two or more types of inheritance.

```python
class A:
    def display(self):
        print("Class A")


class B(A):
    pass


class C(A):
    pass


class D(B, C):
    pass


obj = D()
obj.display()
```

**Output:**
```text
Class A
```

Python uses Method Resolution Order (MRO) to determine which method is called when multiple inheritance paths are involved.

## 4. Method Overriding

Method overriding occurs when a child class defines a method with the same name as a method in its parent class.

The child class implementation is used when called through the child object.

```python
class Animal:
    def sound(self):
        print("Animal makes a sound")


class Dog(Animal):
    def sound(self):
        print("Dog barks")


d = Dog()
d.sound()
```

**Output:**
```text
Dog barks
```

The child class overrides the parent class method.

## 5. super() Function

The `super()` function provides access to methods from a parent class.

It is commonly used to call a parent class constructor or method.

Example:

```python
class Parent:
    def __init__(self):
        print("Parent constructor")


class Child(Parent):
    def __init__(self):
        super().__init__()
        print("Child constructor")


c = Child()
```

**Output:**
```text
Parent constructor
Child constructor
```

### Why Use super()?

- To reuse parent class functionality.
- To avoid repeating parent initialization code.
- To support cooperative multiple inheritance.

## 6. Method Resolution Order (MRO)

MRO determines the order in which Python searches classes for a method or attribute.

We can view the MRO using:

```python
ClassName.mro()
```

Example:

```python
class A:
    pass


class B(A):
    pass


class C(A):
    pass


class D(B, C):
    pass


print(D.mro())
```

The order is:

```text
D → B → C → A → object
```

Python follows the C3 linearization algorithm to calculate MRO.

## 7. Real-World Applications

Inheritance is useful when:

- Different employee types share common properties.
- Different vehicles share common behaviours.
- Different payment methods share a common interface.
- Different user roles share common account functionality.

## 8. Common Mistakes

1. Forgetting to specify the parent class in the child class declaration.
2. Confusing method overriding with method overloading.
3. Forgetting to call `super().__init__()` when parent initialization is required.
4. Assuming multiple inheritance always searches parent classes from left to right without considering MRO.
5. Creating unnecessarily deep inheritance structures.

## 9. Practice Questions

1. Create a parent class `Animal` and child class `Dog`.
2. Demonstrate single inheritance using `Person` and `Student`.
3. Demonstrate multiple inheritance using `Father` and `Mother`.
4. Create a multilevel inheritance example with three classes.
5. Demonstrate method overriding.
6. Use `super()` to call a parent constructor.
7. Print the MRO of a class using multiple inheritance.

## Key Takeaway

Inheritance allows a child class to reuse and extend the functionality of a parent class.

Remember:
- Single inheritance: One parent.
- Multiple inheritance: Multiple parents.
- Multilevel inheritance: Inheritance chain.
- Hierarchical inheritance: One parent, multiple children.
- Hybrid inheritance: Combination of inheritance types.