# 1. Python Lists

## 1. What is a List?

A list is an ordered, mutable collection of elements in Python.

- **Ordered:** Elements maintain their insertion order.
- **Mutable:** We can modify elements after creating a list.
- **Allows duplicates:** The same value can appear multiple times.
- **Multiple data types:** A list can store different types of values.

### Syntax

```python
list_name = [element1, element2, element3]
```

### Example

```python
fruits = ["apple", "banana", "mango"]
print(fruits)
```

**Output:**
```text
['apple', 'banana', 'mango']
```

## 2. Accessing List Elements

We use indexing to access individual elements.

```python
numbers = [10, 20, 30, 40, 50]

print(numbers[0])   # 10
print(numbers[2])   # 30
print(numbers[-1])  # 50
```

- Positive indexing starts from `0`.
- Negative indexing starts from `-1`.

## 3. List Slicing

Slicing extracts a portion of a list.

```python
numbers = [10, 20, 30, 40, 50]

print(numbers[1:4])
print(numbers[:3])
print(numbers[2:])
print(numbers[::-1])
```

## 4. Modifying List Elements

Lists are mutable, so we can change their elements.

```python
fruits = ["apple", "banana", "mango"]

fruits[1] = "orange"

print(fruits)
```

**Output:**
```text
['apple', 'orange', 'mango']
```

## 5. Adding Elements

### append()

Adds one element at the end.

```python
numbers = [10, 20, 30]
numbers.append(40)
print(numbers)
```

### insert()

Adds an element at a specific index.

```python
numbers.insert(1, 15)
print(numbers)
```

### extend()

Adds multiple elements from another iterable.

```python
numbers.extend([50, 60])
print(numbers)
```

## 6. Removing Elements

### remove()

Removes the first matching value.

```python
numbers = [10, 20, 30, 20]
numbers.remove(20)
```

### pop()

Removes and returns an element. Without an index, it removes the last element.

```python
numbers.pop()
numbers.pop(0)
```

### del

Deletes an element or a slice.

```python
del numbers[0]
```

### clear()

Removes all elements.

```python
numbers.clear()
```

## 7. Useful List Methods

| Method | Purpose |
|---|---|
| `append()` | Add one element |
| `extend()` | Add multiple elements |
| `insert()` | Insert at an index |
| `remove()` | Remove a matching value |
| `pop()` | Remove and return an element |
| `clear()` | Remove all elements |
| `index()` | Find the first matching index |
| `count()` | Count occurrences |
| `sort()` | Sort the original list |
| `reverse()` | Reverse the original list |
| `copy()` | Create a shallow copy |

## 8. Built-in Functions

```python
numbers = [40, 10, 30, 20]

print(len(numbers))
print(max(numbers))
print(min(numbers))
print(sum(numbers))
print(sorted(numbers))
```

## 9. List Aliasing and Copying

### Aliasing

When two variables refer to the same list, modifying one affects the other.

```python
a = [1, 2, 3]
b = a

b.append(4)

print(a)
print(b)
```

Both variables refer to the same list.

### Copying

The `copy()` method creates a shallow copy.

```python
a = [1, 2, 3]
b = a.copy()

b.append(4)

print(a)
print(b)
```

Now the two lists are separate outer list objects.

## 10. Common Mistakes

- Using an index that does not exist causes `IndexError`.
- `append()` adds one object; `extend()` adds elements from an iterable.
- `remove()` uses a value, while `pop()` uses an index.
- `sort()` modifies the original list; `sorted()` returns a new sorted list.
- `b = a` does not create a copy.

## 11. Practice Questions

1. Create a list of five numbers and print the first and last elements.
2. Add an element using `append()` and another using `insert()`.
3. Remove an element using `remove()` and `pop()`.
4. Find the largest, smallest, and sum of a list.
5. Reverse a list using slicing.
6. Explain the difference between `b = a` and `b = a.copy()`.

**Mini Challenge:** Given a list of numbers, create a new list containing only the even numbers.