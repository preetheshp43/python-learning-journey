# 3. Python Sets

## 1. What is a Set?

A set is an unordered collection of unique elements in Python.

### Features

- Unordered collection.
- Does not allow duplicate elements.
- Mutable: elements can be added or removed.
- Does not support indexing or slicing.
- Can store different hashable data types.

### Syntax

```python
my_set = {10, 20, 30}
```

## 2. Creating Sets

```python
numbers = {10, 20, 30, 40}
fruits = {"apple", "banana", "mango"}

print(numbers)
print(fruits)
```

### Creating an Empty Set

Use `set()` to create an empty set.

```python
empty_set = set()
print(type(empty_set))
```

**Important:** `{}` creates an empty dictionary, not an empty set.

## 3. Removing Duplicates

Sets automatically remove duplicate elements.

```python
numbers = {10, 20, 10, 30, 20}
print(numbers)
```

Only unique elements remain.

## 4. Adding Elements

### add()

Adds one element.

```python
numbers = {10, 20, 30}
numbers.add(40)

print(numbers)
```

### update()

Adds multiple elements from an iterable.

```python
numbers.update([50, 60, 70])
print(numbers)
```

## 5. Removing Elements

### remove()

Removes an element. Raises `KeyError` if it does not exist.

```python
numbers.remove(20)
```

### discard()

Removes an element without raising an error if it is absent.

```python
numbers.discard(100)
```

### pop()

Removes and returns an arbitrary element.

```python
removed = numbers.pop()
print(removed)
```

### clear()

Removes all elements.

```python
numbers.clear()
```

## 6. Set Operations

Consider two sets:

```python
A = {1, 2, 3, 4}
B = {3, 4, 5, 6}
```

### Union

Combines all unique elements from both sets.

```python
print(A | B)
print(A.union(B))
```

### Intersection

Returns common elements.

```python
print(A & B)
print(A.intersection(B))
```

### Difference

Returns elements present in the first set but not in the second.

```python
print(A - B)
print(A.difference(B))
```

### Symmetric Difference

Returns elements present in either set, but not in both.

```python
print(A ^ B)
print(A.symmetric_difference(B))
```

## 7. Set Relationship Methods

```python
A = {1, 2, 3}
B = {1, 2}
C = {5, 6}

print(B.issubset(A))
print(A.issuperset(B))
print(A.isdisjoint(C))
```

- `issubset()`: Checks whether all elements of one set are in another.
- `issuperset()`: Checks whether a set contains all elements of another.
- `isdisjoint()`: Checks whether two sets have no common elements.

## 8. Membership Testing

```python
fruits = {"apple", "banana", "mango"}

print("apple" in fruits)
print("orange" not in fruits)
```

## 9. Set vs List vs Tuple

| Feature | List | Tuple | Set |
|---|---|---|---|
| Syntax | `[ ]` | `( )` | `{ }` |
| Ordered | Yes | Yes | No |
| Mutable | Yes | No | Yes |
| Duplicates | Yes | Yes | No |
| Indexing | Yes | Yes | No |

## 10. Common Mistakes

- Using `{}` for an empty set instead of `set()`.
- Trying to access set elements using indexes.
- Expecting duplicate values to remain.
- Using `remove()` when an element might not exist.
- Assuming `pop()` removes a particular element.

## 11. Practice Questions

1. Create a set containing five numbers.
2. Add an element using `add()`.
3. Add multiple elements using `update()`.
4. Remove an element using `discard()`.
5. Find the union and intersection of two sets.
6. Find the difference and symmetric difference.
7. Explain why sets do not support indexing.

**Mini Challenge:** Given two lists of numbers, convert them into sets and find their common elements.