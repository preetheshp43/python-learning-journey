# 2. Python Tuples

## 1. What is a Tuple?

A tuple is an ordered collection of elements in Python.

Unlike lists, tuples are **immutable**, meaning we cannot modify their elements after creation.

### Features

- Ordered collection.
- Allows duplicate values.
- Supports different data types.
- Immutable.
- Supports indexing and slicing.

### Syntax

```python
my_tuple = (10, 20, 30)
```

## 2. Creating Tuples

```python
numbers = (10, 20, 30)
fruits = ("apple", "banana", "mango")
mixed = (10, "Python", 3.5, True)

print(numbers)
print(fruits)
print(mixed)
```

### Single Element Tuple

A comma is necessary when creating a tuple with one element.

```python
single = (10,)
print(type(single))
```

Without the comma, `(10)` is just an integer expression.

## 3. Accessing Tuple Elements

Tuples support positive and negative indexing.

```python
numbers = (10, 20, 30, 40, 50)

print(numbers[0])
print(numbers[2])
print(numbers[-1])
```

## 4. Tuple Slicing

```python
numbers = (10, 20, 30, 40, 50)

print(numbers[1:4])
print(numbers[:3])
print(numbers[2:])
print(numbers[::-1])
```

## 5. Tuple Immutability

Once a tuple is created, its elements cannot be reassigned.

```python
numbers = (10, 20, 30)

# This causes TypeError:
# numbers[0] = 100
```

However, we can create a new tuple.

```python
numbers = (100,) + numbers[1:]
print(numbers)
```

## 6. Tuple Methods

Tuples have two main built-in methods.

### count()

Returns how many times a value appears.

```python
numbers = (10, 20, 10, 30, 10)
print(numbers.count(10))
```

### index()

Returns the index of the first occurrence.

```python
numbers = (10, 20, 30, 40)
print(numbers.index(30))
```

## 7. Tuple Packing and Unpacking

### Packing

Combining multiple values into a tuple.

```python
student = "Alex", 21, "AIML"
print(student)
```

### Unpacking

Assigning tuple elements to separate variables.

```python
name, age, course = student

print(name)
print(age)
print(course)
```

The number of variables must match the number of unpacked elements unless extended unpacking is used.

## 8. Tuple Operations

```python
a = (1, 2, 3)
b = (4, 5)

print(a + b)
print(a * 2)
print(2 in a)
print(len(a))
```

## 9. Tuple vs List

| Feature | List | Tuple |
|---|---|---|
| Syntax | `[ ]` | `( )` |
| Ordered | Yes | Yes |
| Mutable | Yes | No |
| Duplicates | Yes | Yes |
| Indexing | Yes | Yes |
| Slicing | Yes | Yes |

## 10. When to Use Tuples?

- When values should not be reassigned.
- When representing fixed collections of values.
- When returning multiple values from a function.
- When using immutable collections as dictionary keys, provided all their elements are hashable.

## 11. Common Mistakes

- Forgetting the comma in a single-element tuple.
- Trying to modify a tuple element.
- Providing a mismatched number of variables during unpacking.
- Assuming parentheses are always required to create a tuple.

## 12. Practice Questions

1. Create a tuple containing five numbers.
2. Print its first and last elements.
3. Extract elements using slicing.
4. Count how many times a number occurs.
5. Unpack a tuple into three variables.
6. Explain the difference between a list and a tuple.

**Mini Challenge:** Create a tuple of five numbers, unpack them into variables, and calculate their total.