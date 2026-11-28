# Iterators and Generators in Python

## 1. What Is an Iterator?

An iterator is an object that allows us to access elements one at a time.

Python uses two important methods:

- `iter()` – Returns an iterator from an iterable.
- `next()` – Returns the next element from an iterator.

### Example

```python
numbers = [10, 20, 30, 40]

iterator = iter(numbers)

print(next(iterator))
print(next(iterator))
print(next(iterator))
print(next(iterator))
```

**Output:**
```text
10
20
30
40
```

Each call to `next()` retrieves the next element.

## 2. Iterable vs Iterator

| Iterable | Iterator |
|---|---|
| An object whose elements can be iterated over | An object that produces elements one at a time |
| Examples: list, tuple, string | Examples: list iterator, generator |
| Can provide an iterator using `iter()` | Supports `next()` |
| Does not necessarily maintain iteration state | Maintains its current iteration position |

Example:

```python
numbers = [1, 2, 3]

iterator = iter(numbers)

print(type(numbers))
print(type(iterator))
```

## 3. StopIteration Exception

When an iterator has no more elements, calling `next()` raises `StopIteration`.

Example:

```python
numbers = [10, 20]

iterator = iter(numbers)

print(next(iterator))
print(next(iterator))
print(next(iterator))
```

The third `next()` raises `StopIteration` because no elements remain.

We can handle this using `try-except`.

```python
numbers = [10, 20]

iterator = iter(numbers)

try:
    print(next(iterator))
    print(next(iterator))
    print(next(iterator))
except StopIteration:
    print("No more elements")
```

**Output:**
```text
10
20
No more elements
```

## 4. Creating a Custom Iterator

We can create our own iterator using a class.

A custom iterator uses two methods:

- `__iter__()` – Returns the iterator object itself.
- `__next__()` – Returns the next value or raises `StopIteration`.

Example:

```python
class MyNumbers:
    def __init__(self):
        self.number = 1

    def __iter__(self):
        return self

    def __next__(self):
        if self.number <= 5:
            value = self.number
            self.number += 1
            return value
        else:
            raise StopIteration


numbers = MyNumbers()

for num in numbers:
    print(num)
```

**Output:**
```text
1
2
3
4
5
```

## 5. What Is a Generator?

A generator is a special type of iterator that produces values one at a time.

Generators are created using:

- A function with the `yield` keyword.
- A generator expression.

Unlike a normal function that returns a result and finishes, a generator can pause and resume execution.

### Example

```python
def generate_numbers():
    yield 10
    yield 20
    yield 30


numbers = generate_numbers()

print(next(numbers))
print(next(numbers))
print(next(numbers))
```

**Output:**
```text
10
20
30
```

## 6. Difference Between return and yield

| return | yield |
|---|---|
| Returns a value and ends the function | Produces a value and pauses the function |
| Function execution finishes | Function can resume later |
| Normally returns a single result | Can produce multiple values over time |
| Does not create a generator by itself | Makes the function a generator |

Example:

```python
def normal_function():
    return 10


def generator_function():
    yield 10
    yield 20
```

## 7. How Does yield Work?

Consider this example:

```python
def numbers():
    print("Starting")
    yield 1

    print("Resuming")
    yield 2

    print("Finished")


result = numbers()

print(next(result))
print(next(result))
```

**Output:**
```text
Starting
1
Resuming
2
```

Explanation:

1. Calling `numbers()` creates a generator; its body does not execute immediately.
2. The first `next()` starts execution and pauses at `yield 1`.
3. The second `next()` resumes from where it stopped and pauses at `yield 2`.
4. The generator resumes again when another value is requested.

## 8. Generator Using a for Loop

We can use a `for` loop to retrieve all values from a generator.

```python
def square_numbers():
    for num in range(1, 6):
        yield num * num


for value in square_numbers():
    print(value)
```

**Output:**
```text
1
4
9
16
25
```

The loop automatically handles the end of the generator.

## 9. Generator Expressions

A generator expression is similar to a list comprehension, but it produces values lazily.

### List Comprehension

```python
numbers = [x * x for x in range(1, 6)]

print(numbers)
```

**Output:**
```text
[1, 4, 9, 16, 25]
```

### Generator Expression

```python
numbers = (x * x for x in range(1, 6))

print(next(numbers))
print(next(numbers))
```

**Output:**
```text
1
4
```

Notice:

- List comprehension uses square brackets `[]`.
- Generator expression uses parentheses `()`.
- A list stores all generated values.
- A generator produces values when requested.

## 10. Memory Efficiency

Generators are useful when processing large amounts of data because they produce values one at a time rather than storing the entire result in a list.

Example:

```python
def large_numbers():
    for num in range(1000000):
        yield num


numbers = large_numbers()

print(next(numbers))
print(next(numbers))
print(next(numbers))
```

The generator produces only the requested values.

**Important:** Generators are not automatically faster in every situation. Their main advantage is lazy evaluation and reduced memory usage when values can be processed one at a time.

## 11. Real-World Applications

Generators are useful for:

- Reading large files line by line.
- Processing large datasets.
- Streaming data.
- Handling continuous sequences.
- Building memory-efficient pipelines.

## 12. Common Mistakes

1. Calling `next()` after a generator is exhausted.
2. Forgetting that a generator pauses at `yield`.
3. Confusing `return` with `yield`.
4. Expecting a generator to store all its values.
5. Trying to reuse an exhausted generator without creating a new one.

## 13. Practice Questions

1. Create an iterator from a list and access its elements using `next()`.
2. Create a custom iterator that produces numbers from 1 to 10.
3. Create a generator that produces even numbers from 2 to 20.
4. Create a generator that produces squares of numbers.
5. Create a generator that yields the first 10 Fibonacci numbers.
6. Explain why generators are memory-efficient.

## Key Takeaway

- Iterators produce elements one at a time.
- `iter()` creates an iterator.
- `next()` retrieves the next element.
- `StopIteration` indicates that no elements remain.
- Generators use `yield` to produce values lazily.
- Generators help reduce memory usage when processing large sequences.