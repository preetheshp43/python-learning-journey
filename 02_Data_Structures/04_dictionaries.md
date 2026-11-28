# 4. Python Dictionaries

## 1. What is a Dictionary?

A dictionary is a mutable collection that stores data in **key-value pairs**.

Each key is used to access its corresponding value.

### Features

- Stores data as key-value pairs.
- Mutable: values can be added, modified, or removed.
- Keys must be unique.
- Keys must be hashable.
- Values can be of different data types.
- Maintains insertion order in modern Python.

### Syntax

```python
student = {
    "name": "Alex",
    "age": 21,
    "course": "AIML"
}
```

## 2. Accessing Dictionary Values

We can access values using their keys.

```python
student = {
    "name": "Alex",
    "age": 21
}

print(student["name"])
print(student["age"])
```

### Using get()

The `get()` method returns the value for a key. If the key is missing, it returns `None` by default instead of raising `KeyError`.

```python
print(student.get("name"))
print(student.get("grade"))
print(student.get("grade", "Not Available"))
```

## 3. Adding and Updating Elements

```python
student = {
    "name": "Alex",
    "age": 21
}

# Adding a new key
student["course"] = "AIML"

# Updating an existing value
student["age"] = 22

print(student)
```

### Using update()

```python
student.update({"city": "Mysuru", "age": 23})
print(student)
```

## 4. Removing Elements

### pop()

Removes a specified key and returns its value.

```python
student.pop("age")
```

### popitem()

Removes and returns the last inserted key-value pair.

```python
student.popitem()
```

### del

Deletes a specific key-value pair.

```python
del student["name"]
```

### clear()

Removes all elements.

```python
student.clear()
```

## 5. Dictionary Methods

| Method | Purpose |
|---|---|
| `keys()` | Returns all keys |
| `values()` | Returns all values |
| `items()` | Returns key-value pairs |
| `get()` | Safely retrieves a value |
| `update()` | Adds or updates entries |
| `pop()` | Removes a specified key |
| `popitem()` | Removes the last inserted pair |
| `clear()` | Removes all entries |
| `copy()` | Creates a shallow copy |

### Examples

```python
student = {"name": "Alex", "age": 21}

print(student.keys())
print(student.values())
print(student.items())
```

## 6. Looping Through Dictionaries

### Looping Through Keys

```python
student = {"name": "Alex", "age": 21}

for key in student:
    print(key)
```

### Looping Through Values

```python
for value in student.values():
    print(value)
```

### Looping Through Key-Value Pairs

```python
for key, value in student.items():
    print(key, value)
```

## 7. Membership Testing

Membership testing checks dictionary keys, not values.

```python
student = {"name": "Alex", "age": 21}

print("name" in student)
print("Alex" in student)
print("Alex" in student.values())
```

## 8. Nested Dictionaries

A dictionary can contain another dictionary.

```python
students = {
    "student1": {
        "name": "Alex",
        "age": 21
    },
    "student2": {
        "name": "Sam",
        "age": 22
    }
}

print(students["student1"]["name"])
```

## 9. Dictionary Comprehension

Dictionary comprehension creates dictionaries in a concise way.

```python
squares = {x: x**2 for x in range(1, 6)}

print(squares)
```

**Output:**

```text
{1: 1, 2: 4, 3: 9, 4: 16, 5: 25}
```

## 10. Common Mistakes

- Trying to access a missing key using square brackets causes `KeyError`.
- Dictionary keys must be unique.
- Membership checks keys by default, not values.
- `keys()`, `values()`, and `items()` return dictionary view objects, not ordinary lists.
- `b = a` creates another reference to the same dictionary; use `copy()` for a shallow copy.

## 11. Practice Questions

1. Create a dictionary containing a person's name, age, and city.
2. Access values using square brackets and `get()`.
3. Add a new key-value pair.
4. Update an existing value.
5. Remove an entry using `pop()`.
6. Print all keys and values using loops.
7. Create a nested dictionary containing two students.
8. Create a dictionary of numbers and their squares using comprehension.

**Mini Challenge:** Given a dictionary of product names and prices, calculate the total price of all products.