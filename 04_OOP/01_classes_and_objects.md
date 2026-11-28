# Classes and Objects in Python

## 1. What Is OOP?

OOP stands for Object-Oriented Programming.

It is a programming approach based on classes and objects.

OOP helps us organize code, reuse functionality, and represent real-world entities in programs.

The four main pillars of OOP are:

1. Encapsulation
2. Inheritance
3. Polymorphism
4. Abstraction

## 2. What Is a Class?

A class is a blueprint or template used to create objects.

It defines the properties (attributes) and behaviours (methods) that its objects can have.

### Syntax

```python
class ClassName:
    # Attributes and methods
    pass
```

### Example

```python
class Student:
    name = "Alex"
    age = 21

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)
```

Here:
- `Student` is the class.
- `name` and `age` are attributes.
- `display()` is a method.

## 3. What Is an Object?

An object is an instance of a class.

We create objects by calling the class.

### Example

```python
class Student:
    name = "Alex"

    def display(self):
        print("Student name:", self.name)


s1 = Student()

s1.display()
```

**Output:**

```text
Student name: Alex
```

Here:
- `Student` is the class.
- `s1` is an object.
- `s1.display()` calls the method.

## 4. The self Parameter

`self` refers to the current object.

It allows us to access the attributes and methods belonging to that particular object.

Example:

```python
class Student:
    def display(self):
        print("Hello from Student class")


s1 = Student()
s1.display()
```

When we call:

```python
s1.display()
```

Python internally passes `s1` as the first argument to the method.

Conceptually, this is equivalent to:

```python
Student.display(s1)
```

**Important:** `self` is a naming convention, not a reserved keyword. However, it is strongly recommended to use it.

## 5. Constructor — __init__()

A constructor-like initializer is used to initialize an object's attributes when it is created.

In Python, `__init__()` is automatically called after a new instance is created.

Example:

```python
class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)


s1 = Student("Alex", 21)
s2 = Student("Sam", 22)

s1.display()
s2.display()
```

**Output:**

```text
Name: Alex
Age: 21
Name: Sam
Age: 22
```

Explanation:

- `__init__()` initializes the object.
- `self.name` stores the name in the current object.
- `self.age` stores the age in the current object.
- Each object can have different attribute values.

## 6. Instance Variables

Instance variables belong to individual objects.

They are generally created using `self`.

Example:

```python
class Student:
    def __init__(self, name):
        self.name = name


s1 = Student("Alex")
s2 = Student("Sam")

print(s1.name)
print(s2.name)
```

**Output:**

```text
Alex
Sam
```

Changing one object's instance variable does not automatically change another object's variable.

## 7. Instance Methods

Instance methods operate on individual objects.

They take `self` as their first parameter.

Example:

```python
class Calculator:
    def add(self, a, b):
        return a + b


c1 = Calculator()

print(c1.add(10, 20))
```

**Output:**

```text
30
```

## 8. Class Variables vs Instance Variables

### Class Variables

Class variables are shared by instances unless an instance shadows the class attribute with its own attribute.

### Instance Variables

Instance variables belong to individual objects.

Example:

```python
class Student:
    college = "ABC College"

    def __init__(self, name):
        self.name = name


s1 = Student("Alex")
s2 = Student("Sam")

print(s1.college)
print(s2.college)

print(s1.name)
print(s2.name)
```

**Output:**

```text
ABC College
ABC College
Alex
Sam
```

| Class Variable | Instance Variable |
|---|---|
| Defined in the class body | Usually defined using `self` |
| Shared through the class | Belongs to an individual object |
| Can be accessed using the class name | Accessed through an object |

## 9. Multiple Objects

We can create multiple objects from the same class.

Each object has its own instance data.

```python
class Car:
    def __init__(self, brand, color):
        self.brand = brand
        self.color = color

    def display(self):
        print(self.brand, self.color)


car1 = Car("Toyota", "Black")
car2 = Car("Honda", "White")

car1.display()
car2.display()
```

**Output:**

```text
Toyota Black
Honda White
```

## 10. Real-World Applications

Classes and objects are useful for representing:

- Students and employees.
- Bank accounts.
- Cars and vehicles.
- Products in shopping applications.
- Users in web applications.
- Machine learning models and their configurations.

## 11. Common Mistakes

1. Forgetting `self` in instance methods.
2. Forgetting to use `self.attribute` when creating instance variables.
3. Confusing a class with an object.
4. Calling an instance method without providing the required arguments.
5. Confusing class variables with instance variables.

## 12. Practice Questions

1. Create a `Student` class with name, age, and course.
2. Create two objects with different values.
3. Create a method to display student details.
4. Create a `BankAccount` class with account holder and balance.
5. Create a `Car` class with brand, model, and year.

## Key Takeaway

- A class is a blueprint.
- An object is an instance of a class.
- `self` refers to the current object.
- `__init__()` initializes an object's attributes.
- Instance variables belong to individual objects.
- Class variables are shared through the class unless shadowed.