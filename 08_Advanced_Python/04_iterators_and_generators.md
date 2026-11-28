# 4. Iterators and Generators in Python

## 1. What is an Iterable?

An iterable is an object that allows us to access its elements one at a time.

Examples:
- Lists
- Tuples
- Strings
- Dictionaries
- Sets

```python
numbers = [10, 20, 30]

for num in numbers:
    print(num)
```

## 2. What is an Iterator?

An iterator is an object that produces elements one at a time.

It remembers its current position and returns the next element when requested.

Python provides two important functions:

- `iter()` — creates an iterator from an iterable.
- `next()` — retrieves the next element.

### Example

```python
numbers = [10, 20, 30]

iterator = iter(numbers)

print(next(iterator))
print(next(iterator))
print(next(iterator))
```

Output:

```text
10
20
30
```

When no elements remain, calling `next()` raises `StopIteration`.

## 3. Handling StopIteration

```python
numbers = [10, 20]

iterator = iter(numbers)

print(next(iterator))
print(next(iterator))

try:
    print(next(iterator))
except StopIteration:
    print("No more elements")
```

`StopIteration` indicates that an iterator has no more values to provide.

## 4. Creating a Custom Iterator

We can create our own iterator using a class.

An iterator class generally implements:

- `__iter__()` — returns the iterator object.
- `__next__()` — returns the next element or raises `StopIteration`.

### Example

```python
class Count:
    def __init__(self, limit):
        self.limit = limit
        self.current = 1

    def __iter__(self):
        return self

    def __next__(self):
        if self.current <= self.limit:
            value = self.current
            self.current += 1
            return value

        raise StopIteration

counter = Count(3)

for num in counter:
    print(num)
```

Output:

```text
1
2
3
```

## 5. What is a Generator?

A generator is a special type of iterator created using a function containing the `yield` keyword.

Generators produce values one at a time instead of creating and storing the entire sequence at once.

### Example

```python
def generate_numbers():
    yield 10
    yield 20
    yield 30

result = generate_numbers()

print(next(result))
print(next(result))
print(next(result))
```

Output:

```text
10
20
30
```

## 6. Difference Between return and yield

| return | yield |
|---|---|
| Returns a value and exits the function | Produces a value and pauses the function |
| Function execution ends | Function can resume later |
| Does not make a function a generator by itself | Makes the function a generator |

### Example

```python
def normal_function():
    return 10

def generator_function():
    yield 10
    yield 20
```

## 7. How yield Works

When Python encounters `yield`:

1. It produces the current value.
2. It pauses function execution.
3. It remembers the function's local state.
4. When `next()` is called again, execution resumes from where it paused.

### Example

```python
def demo():
    print("Start")
    yield 10

    print("Middle")
    yield 20

    print("End")

result = demo()

print(next(result))
print(next(result))
```

## 8. Generator Expressions

Generator expressions provide a concise way to create generators.

### List Comprehension

```python
squares = [x * x for x in range(5)]
print(squares)
```

### Generator Expression

```python
squares = (x * x for x in range(5))

for value in squares:
    print(value)
```

A list comprehension creates a list immediately, while a generator expression produces values lazily.

## 9. Memory Efficiency

Generators are useful when working with large amounts of data.

A list stores all its generated elements in memory.

A generator produces elements as needed, which can reduce memory usage.

```python
def large_numbers():
    for num in range(1, 1000001):
        yield num

numbers = large_numbers()

print(next(numbers))
print(next(numbers))
```

The generator does not need to create a list containing all one million numbers.

## 10. Practical Example: Fibonacci Generator

```python
def fibonacci(limit):
    a, b = 0, 1

    for _ in range(limit):
        yield a
        a, b = b, a + b

for num in fibonacci(7):
    print(num)
```

Output:

```text
0
1
1
2
3
5
8
```

## 11. Common Mistakes

1. Confusing an iterable with an iterator.
2. Forgetting that `next()` advances the iterator.
3. Not handling `StopIteration` when manually requesting values.
4. Assuming `yield` terminates a function like `return`.
5. Trying to reuse an exhausted generator.

## 12. Practice Questions

1. What is an iterable?
2. What is an iterator?
3. What is the difference between `iter()` and `next()`?
4. What is `StopIteration`?
5. What are `__iter__()` and `__next__()`?
6. What is a generator?
7. What is the difference between `return` and `yield`?
8. What is lazy evaluation?
9. Why are generators memory-efficient?

## 13. Coding Practice

1. Create an iterator that produces numbers from 1 to 5.
2. Create a generator that produces even numbers.
3. Create a Fibonacci generator.
4. Create a generator that produces squares of numbers.
5. Compare a list comprehension with a generator expression.