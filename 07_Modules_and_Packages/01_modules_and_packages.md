# 1. Modules and Packages in Python

## 1. What is a Module?

A module is a Python file (`.py`) that contains reusable code, such as functions, variables, and classes.

Modules help us organize code and reuse it in multiple programs.

### Example

Create a file named `math_operations.py`:

```python
def add(a, b):
    return a + b

def multiply(a, b):
    return a * b
```

We can use these functions in another Python file.

## 2. Importing Modules

Python provides different ways to import modules.

### Import the Entire Module

```python
import math

print(math.sqrt(25))
print(math.pi)
```

### Import Specific Functions

```python
from math import sqrt, pi

print(sqrt(25))
print(pi)
```

### Import Using an Alias

```python
import math as m

print(m.sqrt(36))
```

### Import Everything

```python
from math import *

print(sqrt(49))
```

Using `*` is generally discouraged because it can cause naming conflicts and make code harder to understand.

## 3. Built-in Modules

Python provides many built-in modules.

| Module | Purpose |
|---|---|
| `math` | Mathematical operations |
| `random` | Generate random values |
| `datetime` | Work with dates and times |
| `os` | Interact with the operating system |
| `sys` | Access Python interpreter information |
| `time` | Work with time-related operations |

### Example: Random Module

```python
import random

print(random.randint(1, 10))
print(random.choice(["Apple", "Banana", "Orange"]))
```

### Example: Datetime Module

```python
import datetime

current_date = datetime.datetime.now()
print(current_date)
```

## 4. Creating and Importing Custom Modules

We can create our own modules by writing Python code in separate `.py` files.

Example structure:

```text
project/
    main.py
    calculator.py
```

`calculator.py`:

```python
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b
```

`main.py`:

```python
import calculator

print(calculator.add(10, 5))
print(calculator.subtract(10, 5))
```

Both files should be accessible through the appropriate Python import path.

## 5. What is a Package?

A package is a way to organize related Python modules into directories.

A package commonly contains an `__init__.py` file, which can be used to mark and initialize the package.

### Example Structure

```text
my_package/
    __init__.py
    calculator.py
    greetings.py

main.py
```

Importing from a package:

```python
from my_package import calculator

print(calculator.add(10, 20))
```

Importing a specific function:

```python
from my_package.calculator import add

print(add(10, 20))
```

## 6. Module vs Package

| Module | Package |
|---|---|
| A Python file | A directory that organizes modules |
| Contains reusable code | Contains related modules and possibly subpackages |
| Example: `calculator.py` | Example: `my_package/` |

## 7. What is a Library?

A library is a collection of reusable code that helps developers perform particular tasks.

Examples:

- NumPy — numerical computing.
- Pandas — data manipulation and analysis.
- Matplotlib — data visualization.
- Requests — making HTTP requests.

Libraries may contain multiple modules and packages.

## 8. `if __name__ == "__main__"`

Python provides a special variable called `__name__`.

When a Python file runs directly, its `__name__` value is `"__main__"`.

When the file is imported into another module, its `__name__` is usually the module's name.

### Example

```python
def greet():
    print("Hello!")

if __name__ == "__main__":
    greet()
```

This ensures that `greet()` runs only when the file is executed directly, not simply when it is imported.

## 9. Common Mistakes

1. Forgetting to import a module before using it.
2. Using incorrect module or package names.
3. Naming your own file after a standard library module, such as `random.py`.
4. Creating circular imports between modules.
5. Confusing modules, packages, and libraries.

## 10. Practice Questions

1. What is a module in Python?
2. What is the difference between a module and a package?
3. What is the purpose of `import`?
4. What is the difference between `import math` and `from math import sqrt`?
5. What is the purpose of `__init__.py`?
6. What does `if __name__ == "__main__"` do?

## 11. Coding Practice

1. Create a custom module containing addition, subtraction, multiplication, and division functions.
2. Import that module into another Python file and use its functions.
3. Create a package containing two modules.
4. Use the `random` module to generate five random numbers.
5. Display the current date and time using `datetime`.