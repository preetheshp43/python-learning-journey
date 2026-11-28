# 3. Python Strings and String Methods

## 3.1 What is a String?

A string is a sequence of characters enclosed within single quotes, double quotes, or triple quotes.

Strings are used to store text such as names, messages, addresses, and descriptions.

### Example

```python
name = "Alex"
language = 'Python'
message = """Welcome to Python programming"""
```

### Checking the Data Type

```python
text = "Hello Python"

print(type(text))
```

Output:

```text
<class 'str'>
```

---

## 3.2 String Indexing

Indexing is used to access individual characters from a string.

Python supports two types of indexing:

### 1. Positive Indexing

Positive indexing starts from `0` (left to right).

```text
 P   Y   T   H   O   N
 0   1   2   3   4   5
```

Example:

```python
language = "PYTHON"

print(language[0])
print(language[2])
print(language[5])
```

Output:

```text
P
T
N
```

### 2. Negative Indexing

Negative indexing starts from `-1` (right to left).

```text
 P    Y    T    H    O    N
-6   -5   -4   -3   -2   -1
```

Example:

```python
language = "PYTHON"

print(language[-1])
print(language[-3])
print(language[-6])
```

Output:

```text
N
H
P
```

**Important:** Accessing an index outside the valid range raises an `IndexError`.

---

## 3.3 String Slicing

Slicing is used to extract a portion of a string.

### Syntax

```python
string[start:stop:step]
```

- `start`: Starting index (included).
- `stop`: Ending index (excluded).
- `step`: Number of positions to move each time.

### Example 1: Basic Slicing

```python
text = "PYTHON"

print(text[0:3])
print(text[2:5])
```

Output:

```text
PYT
THO
```

### Example 2: Omitting Start and Stop

```python
text = "PYTHON"

print(text[:3])
print(text[3:])
```

Output:

```text
PYT
HON
```

### Example 3: Using Step

```python
text = "PYTHON"

print(text[::2])
print(text[1::2])
```

Output:

```text
PTO
YHN
```

### Example 4: Reversing a String

```python
text = "PYTHON"

print(text[::-1])
```

Output:

```text
NOHTYP
```

---

## 3.4 String Concatenation

Concatenation means combining two or more strings using the `+` operator.

```python
first = "Hello"
second = "Python"

result = first + " " + second

print(result)
```

Output:

```text
Hello Python
```

**Important:** The `+` operator cannot directly concatenate a string and an integer.

```python
age = 21

# print("Age: " + age)  # TypeError
print("Age: " + str(age))
```

Output:

```text
Age: 21
```

---

## 3.5 String Repetition

The `*` operator repeats a string a specified number of times.

```python
text = "Python "

print(text * 3)
```

Output:

```text
Python Python Python
```

---

## 3.6 String Immutability

Strings are immutable in Python.

This means that once a string is created, its individual characters cannot be modified directly.

### Example

```python
text = "Python"

# text[0] = "J"  # TypeError

text = "J" + text[1:]

print(text)
```

Output:

```text
Jython
```

The original string was not modified. Instead, a new string was created and assigned to the variable.

---

## 3.7 Important String Methods

String methods are built-in operations used to process and manipulate strings.

### 1. `upper()`

Converts all characters to uppercase.

```python
text = "hello python"

print(text.upper())
```

Output:

```text
HELLO PYTHON
```

### 2. `lower()`

Converts all characters to lowercase.

```python
text = "HELLO PYTHON"

print(text.lower())
```

Output:

```text
hello python
```

### 3. `capitalize()`

Converts the first character to uppercase and the remaining characters to lowercase.

```python
text = "hello PYTHON"

print(text.capitalize())
```

Output:

```text
Hello python
```

### 4. `title()`

Converts the first character of each word to uppercase.

```python
text = "welcome to python programming"

print(text.title())
```

Output:

```text
Welcome To Python Programming
```

### 5. `strip()`

Removes leading and trailing whitespace.

```python
text = "   Python   "

print(text.strip())
```

Output:

```text
Python
```

Other related methods:

- `lstrip()` removes leading whitespace.
- `rstrip()` removes trailing whitespace.

### 6. `replace()`

Replaces a specified substring with another substring.

```python
text = "I like Java"

result = text.replace("Java", "Python")

print(result)
```

Output:

```text
I like Python
```

### 7. `split()`

Splits a string into a list using a separator.

```python
text = "apple,banana,orange"

result = text.split(",")

print(result)
```

Output:

```text
['apple', 'banana', 'orange']
```

### 8. `join()`

Combines elements of an iterable into a single string using a separator.

```python
fruits = ["apple", "banana", "orange"]

result = ", ".join(fruits)

print(result)
```

Output:

```text
apple, banana, orange
```

### 9. `find()`

Returns the index of the first occurrence of a substring. Returns `-1` if it is not found.

```python
text = "Hello Python"

print(text.find("Python"))
print(text.find("Java"))
```

Output:

```text
6
-1
```

### 10. `count()`

Counts the number of occurrences of a substring.

```python
text = "banana"

print(text.count("a"))
```

Output:

```text
3
```

### 11. `startswith()`

Checks whether a string starts with a particular substring.

```python
text = "Python programming"

print(text.startswith("Python"))
```

Output:

```text
True
```

### 12. `endswith()`

Checks whether a string ends with a particular substring.

```python
text = "programming.py"

print(text.endswith(".py"))
```

Output:

```text
True
```

### 13. `isalpha()`

Returns `True` if all characters are alphabetic and the string is not empty.

```python
text = "Python"

print(text.isalpha())
```

Output:

```text
True
```

### 14. `isdigit()`

Returns `True` if all characters are digits and the string is not empty.

```python
text = "12345"

print(text.isdigit())
```

Output:

```text
True
```

### 15. `isalnum()`

Returns `True` if all characters are alphanumeric (letters or digits) and the string is not empty.

```python
text = "Python123"

print(text.isalnum())
```

Output:

```text
True
```

---

## 3.8 String Formatting

String formatting allows us to insert values into strings.

### 1. f-Strings

F-strings are a modern and readable way to format strings.

```python
name = "Alex"
age = 21

print(f"My name is {name} and I am {age} years old.")
```

Output:

```text
My name is Alex and I am 21 years old.
```

Expressions can also be included:

```python
a = 10
b = 20

print(f"Total: {a + b}")
```

Output:

```text
Total: 30
```

### 2. `format()` Method

```python
name = "Alex"
age = 21

print("Name: {}, Age: {}".format(name, age))
```

Output:

```text
Name: Alex, Age: 21
```

### 3. Percent Formatting

```python
name = "Alex"
age = 21

print("Name: %s, Age: %d" % (name, age))
```

Output:

```text
Name: Alex, Age: 21
```

**Recommendation:** Prefer f-strings for most modern Python code.

---

## 3.9 Escape Characters

Escape characters are special sequences used to represent certain characters inside strings.

| Escape Character | Meaning |
|---|---|
| `\n` | New line |
| `\t` | Tab |
| `\\` | Backslash |
| `\'` | Single quote |
| `\"` | Double quote |

### Example

```python
print("Hello\nPython")
print("Hello\tPython")
print("It's a Python course")
print("Path: C:\\Users\\Alex")
```

Output:

```text
Hello
Python
Hello    Python
It's a Python course
Path: C:\Users\Alex
```

---

## 3.10 Membership Operators with Strings

The `in` and `not in` operators check whether a substring exists inside a string.

```python
text = "Python programming"

print("Python" in text)
print("Java" not in text)
```

Output:

```text
True
True
```

String membership checks are case-sensitive.

```python
text = "Python"

print("python" in text)
```

Output:

```text
False
```

---

## 3.11 Practical Example: Text Processing

```python
message = "   welcome to python programming   "

cleaned_message = message.strip()
formatted_message = cleaned_message.title()

print("Original:", message)
print("Cleaned:", cleaned_message)
print("Formatted:", formatted_message)
print("Length:", len(cleaned_message))
```

Output:

```text
Original:    welcome to python programming
Cleaned: welcome to python programming
Formatted: Welcome To Python Programming
Length: 29
```

### Why is this useful?

String processing is commonly used in:

- Cleaning user input.
- Processing CSV and text files.
- Searching for keywords.
- Formatting messages.
- Preparing text for data analysis and machine learning.

---

## 3.12 Common Mistakes

1. Trying to modify a string character directly.
2. Forgetting that the stop index in slicing is excluded.
3. Confusing `find()` with `index()`: `find()` returns `-1` when absent, while `index()` raises `ValueError`.
4. Forgetting that string comparisons are case-sensitive.
5. Assuming `strip()` removes whitespace from the middle of a string.
6. Forgetting that methods such as `replace()` return a new string rather than changing the original.

---

## 3.13 Practice Questions

1. Create a string and print its first and last characters.
2. Reverse a string using slicing.
3. Extract the word `"Python"` from `"I love Python programming"`.
4. Convert a string to uppercase and lowercase.
5. Remove extra spaces from a string.
6. Replace `"Java"` with `"Python"` in a sentence.
7. Count how many times the letter `"a"` appears in a word.
8. Check whether a string contains only digits.
9. Split a sentence into individual words.
10. Join a list of words into one sentence.

## Key Takeaways

- Strings are sequences of characters.
- Indexing accesses individual characters.
- Slicing extracts portions of strings.
- Strings are immutable.
- String methods help process and manipulate text.
- F-strings provide readable string formatting.
- Escape characters represent special characters.
- Membership operators search for substrings.