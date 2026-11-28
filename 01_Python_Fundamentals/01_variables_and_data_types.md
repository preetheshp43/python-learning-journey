# 1. Python Variables and Data Types

## 1.1 What is a Variable?

A variable is a name used to store or reference a value in a program.

Variables help us store information and reuse it whenever required.

### Syntax

```python
variable_name = value
```

### Example

```python
name = "Preethesh"
age = 20
height = 5.3

print(name)
print(age)
print(height)
```

### Output

```text
Preethesh
20
5.3
```

### How does it work?

- `name` refers to the string `"Preethesh"`.
- `age` refers to the integer `20`.
- `height` refers to the float `5.3`.
- `print()` displays the values.

**Important:** Python does not require us to declare a variable's data type explicitly.

---

## 1.2 Rules for Naming Variables

Python has certain rules for naming variables.

1. A variable name must start with a letter or underscore.
2. It cannot start with a number.
3. It can contain letters, numbers, and underscores.
4. Variable names are case-sensitive.
5. Python keywords cannot be used as variable names.

### Valid variable names

```python
name = "Preethesh"
age = 20
student_name = "Rahul"
_marks = 85
number1 = 100
```

### Invalid variable names

```python
1name = "Preethesh"  # Cannot start with a number
student-name = "Rahul"  # Hyphens are not allowed
class = 10  # class is a Python keyword
```

### Naming convention

Python commonly follows `snake_case` for variable names.

```python
student_name = "Preethesh"
total_marks = 450
is_logged_in = True
```

---

## 1.3 What are Data Types?

A data type defines the kind of value a variable refers to.

Python provides several built-in data types.

### 1. Integer (`int`)

Stores whole numbers without decimal points.

```python
age = 20
number = -50

print(type(age))
print(type(number))
```

Output:

```text
<class 'int'>
<class 'int'>
```

### 2. Float (`float`)

Stores numbers containing decimal points.

```python
price = 99.50
height = 5.3

print(type(price))
```

Output:

```text
<class 'float'>
```

### 3. String (`str`)

Stores text or a sequence of characters.

Strings can be written using single quotes, double quotes, or triple quotes.

```python
name = "Preethesh"
college = 'AJIET'
message = """Welcome to Python"""

print(type(name))
```

Output:

```text
<class 'str'>
```

### 4. Boolean (`bool`)

Stores one of two values:

- `True`
- `False`

```python
is_student = True
is_placed = False

print(type(is_student))
```

Output:

```text
<class 'bool'>
```

### 5. Complex (`complex`)

Stores complex numbers containing real and imaginary parts.

```python
number = 3 + 5j

print(number)
print(type(number))
```

Output:

```text
(3+5j)
<class 'complex'>
```

### 6. None (`NoneType`)

`None` represents the absence of a value.

```python
result = None

print(result)
print(type(result))
```

Output:

```text
None
<class 'NoneType'>
```

---

## 1.4 Checking Data Types Using `type()`

The `type()` function tells us the data type of a value.

```python
name = "Python"
age = 20
marks = 89.5
is_passed = True

print(type(name))
print(type(age))
print(type(marks))
print(type(is_passed))
```

Output:

```text
<class 'str'>
<class 'int'>
<class 'float'>
<class 'bool'>
```

## 1.5 Type Conversion (Type Casting)

Type conversion means converting a value from one data type to another.

Python provides built-in conversion functions.

| Function | Purpose |
|---|---|
| `int()` | Converts a compatible value to an integer |
| `float()` | Converts a compatible value to a float |
| `str()` | Converts a value to a string |
| `bool()` | Converts a value to a boolean |
| `complex()` | Converts a compatible value to a complex number |

### Example 1: String to Integer

```python
number = "100"

converted_number = int(number)

print(converted_number)
print(type(converted_number))
```

Output:

```text
100
<class 'int'>
```

### Example 2: Integer to Float

```python
number = 25

result = float(number)

print(result)
print(type(result))
```

Output:

```text
25.0
<class 'float'>
```

### Example 3: Integer to String

```python
age = 20

result = str(age)

print(result)
print(type(result))
```

Output:

```text
20
<class 'str'>
```

### Important: Invalid Type Conversion

Not every value can be converted into every data type.

```python
number = "hello"
result = int(number)
```

This raises a `ValueError` because `"hello"` is not a valid integer representation.

---

## 1.6 Dynamic Typing in Python

Python is a dynamically typed language.

This means we do not need to declare the data type of a variable. Its type is determined at runtime and the same variable name can later refer to a value of another type.

### Example

```python
value = 100
print(type(value))

value = "Python"
print(type(value))
```

Output:

```text
<class 'int'>
<class 'str'>
```

The variable `value` first refers to an integer and later refers to a string.

---

## 1.7 Practical Example: Student Information

```python
student_name = "Preethesh"
age = 20
cgpa = 8.80
is_student = True

print("Student Name:", student_name)
print("Age:", age)
print("CGPA:", cgpa)
print("Is Student:", is_student)
```

Output:

```text
Student Name: Preethesh
Age: 20
CGPA: 8.8
Is Student: True
```

### Why is this useful?

In real-world applications, variables and data types help us store:

- User information
- Product prices
- Student marks
- Login status
- Application settings

---

## 1.8 Common Mistakes

1. **Using an undefined variable**

   ```python
   print(username)
   ```

   If `username` has not been defined, Python raises a `NameError`.

2. **Mixing strings and integers directly**

   ```python
   age = 20
   print("Age: " + age)
   ```

   This raises a `TypeError`. Use `str(age)` or a formatted string instead.

3. **Using invalid variable names**

   ```python
   2number = 10
   ```

   Variable names cannot start with numbers.

4. **Assuming `input()` returns an integer**

   ```python
   age = input("Enter age: ")
   ```

   `input()` returns a string. Convert it when you need a number:

   ```python
   age = int(input("Enter age: "))
   ```

---

## 1.9 Practice Questions

Try solving these without looking at the solutions.

1. Create variables to store your name, age, college, and CGPA.
2. Print the data type of each variable.
3. Convert the string `"250"` into an integer.
4. Convert the integer `500` into a float.
5. Create a variable and change its value from an integer to a string.
6. Take two numbers as input and print their sum.


## Key Takeaways

- Variables store or reference values.
- Python does not require explicit variable type declarations.
- Common built-in types include `int`, `float`, `str`, `bool`, `complex`, and `NoneType`.
- `type()` checks the type of a value.
- Type casting converts values between compatible types.
- Python supports dynamic typing.
- `input()` returns a string by default.

**Learning principle:** Understand the concept, write the code yourself, and practise until you can explain why it works.