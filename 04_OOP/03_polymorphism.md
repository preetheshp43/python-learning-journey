# Polymorphism in Python

## 1. What Is Polymorphism?

Polymorphism means **one name, many forms**.

In OOP, polymorphism allows the same method, function, or operator to behave differently depending on the object or data type.

Example from real life:

- A person can walk.
- A bird can fly.
- A fish can swim.

Different objects can perform different behaviours.

## 2. Types of Polymorphism in Python

Commonly discussed forms include:

1. Compile-time polymorphism
2. Runtime polymorphism

Python mainly supports polymorphic behaviour through runtime method overriding, duck typing, and other dynamic features.

## 3. Method Overriding

Method overriding occurs when a child class provides its own implementation of a method already defined in its parent class.

Example:

```python
class Animal:
    def sound(self):
        print("Animal makes a sound")


class Dog(Animal):
    def sound(self):
        print("Dog barks")


class Cat(Animal):
    def sound(self):
        print("Cat meows")


d = Dog()
c = Cat()

d.sound()
c.sound()
```

**Output:**
```text
Dog barks
Cat meows
```

Explanation:

- Both classes have a method named `sound()`.
- The method behaves differently depending on the object.
- This is runtime polymorphism.

## 4. Polymorphism Using a Common Function

We can create one function that works with different objects.

```python
class Dog:
    def sound(self):
        print("Dog barks")


class Cat:
    def sound(self):
        print("Cat meows")


def make_sound(animal):
    animal.sound()


d = Dog()
c = Cat()

make_sound(d)
make_sound(c)
```

**Output:**
```text
Dog barks
Cat meows
```

The same function works with different objects.

## 5. Duck Typing

Duck typing is a feature of Python's dynamic typing.

It means that an object's suitability is determined by the methods and behaviours it provides, rather than its actual class.

The common idea is:

"If it behaves like a duck, Python can treat it like a duck."

Example:

```python
class Dog:
    def sound(self):
        print("Bark")


class Cat:
    def sound(self):
        print("Meow")


class Robot:
    def sound(self):
        print("Beep")


def make_sound(obj):
    obj.sound()


make_sound(Dog())
make_sound(Cat())
make_sound(Robot())
```

**Output:**
```text
Bark
Meow
Beep
```

Notice that these classes do not need to inherit from a common parent class.

They only need to provide the required `sound()` method.

## 6. Operator Overloading

Operator overloading allows operators to behave differently depending on the objects they operate on.

Python uses special methods, also called magic methods or dunder methods, to implement this behaviour.

Example:

```python
print(10 + 20)
print("Hello " + "Python")
```

**Output:**
```text
30
Hello Python
```

The `+` operator performs addition for numbers and concatenation for strings.

### Custom Operator Overloading

We can define how operators work for our own classes.

Example:

```python
class Number:
    def __init__(self, value):
        self.value = value

    def __add__(self, other):
        return self.value + other.value


n1 = Number(10)
n2 = Number(20)

print(n1 + n2)
```

**Output:**
```text
30
```

Here:
- `__add__()` defines the behaviour of the `+` operator.
- `n1 + n2` internally calls `n1.__add__(n2)`.

Other common operator methods:

| Operator | Special Method |
|---|---|
| `+` | `__add__()` |
| `-` | `__sub__()` |
| `*` | `__mul__()` |
| `/` | `__truediv__()` |
| `==` | `__eq__()` |
| `<` | `__lt__()` |
| `>` | `__gt__()` |

## 7. Method Overloading in Python

Method overloading means defining multiple methods with the same name but different parameter lists.

Languages such as Java support traditional method overloading.

Python does not support traditional method overloading based only on different parameter lists.

If we define the same method name multiple times in a class, the latest definition replaces the earlier one.

However, we can achieve similar flexibility using default arguments or variable-length arguments.

Example using default arguments:

```python
class Calculator:
    def add(self, a, b, c=0):
        return a + b + c


calc = Calculator()

print(calc.add(10, 20))
print(calc.add(10, 20, 30))
```

**Output:**
```text
30
60
```

The method supports different numbers of arguments.

## 8. Real-World Applications

Polymorphism is useful in:

- Payment systems supporting different payment methods.
- Different database implementations sharing common operations.
- Different notification systems using a common interface.
- Machine learning models exposing common methods.
- Applications supporting different file formats.

## 9. Common Mistakes

1. Confusing inheritance with polymorphism.
2. Assuming method overriding and method overloading are identical.
3. Assuming Python supports traditional method overloading automatically.
4. Forgetting that operator overloading uses special methods.
5. Assuming duck typing requires inheritance.

## 10. Practice Questions

1. Create `Dog` and `Cat` classes with the same `sound()` method.
2. Create one function that accepts different objects and calls their methods.
3. Demonstrate duck typing using three unrelated classes.
4. Overload the `+` operator for a custom class.
5. Demonstrate flexible method arguments using default parameters.

## Key Takeaway

Polymorphism allows the same interface or operation to work with different objects.

Remember:

- Method overriding: Child class changes inherited behaviour.
- Duck typing: Objects are used based on the behaviour they provide.
- Operator overloading: Operators work with custom objects.
- Flexible arguments: Help achieve overloading-like behaviour in Python.