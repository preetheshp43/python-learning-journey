# 3. Functional Programming in Python

## 1. What is Functional Programming?

Functional programming is a programming approach where functions are used to process and transform data.

Python supports functional programming through:
- Lambda functions
- `map()`
- `filter()`
- `reduce()`

## 2. Lambda Functions

A lambda function is a small anonymous function defined using the `lambda` keyword.

### Syntax

```python
lambda arguments: expression
```

### Example

```python
square = lambda x: x * x

print(square(5))
```

Output:
```text
25
```

### Multiple Arguments

```python
add = lambda a, b: a + b

print(add(10, 20))
```

Output:
```text
30
```

A lambda function can contain only one expression.

## 3. map() Function

The `map()` function applies a given function to every element in an iterable.

### Syntax

```python
map(function, iterable)
```

### Example

```python
numbers = [1, 2, 3, 4, 5]

squares = list(map(lambda x: x * x, numbers))

print(squares)
```

Output:
```text
[1, 4, 9, 16, 25]
```

**Important:** `map()` returns an iterator, so we often convert it into a list to see all its results.

## 4. filter() Function

The `filter()` function selects elements from an iterable based on a condition.

### Syntax

```python
filter(function, iterable)
```

### Example

```python
numbers = [1, 2, 3, 4, 5, 6]

even_numbers = list(filter(lambda x: x % 2 == 0, numbers))

print(even_numbers)
```

Output:
```text
[2, 4, 6]
```

Only elements for which the function returns `True` are included.

## 5. reduce() Function

The `reduce()` function repeatedly applies a function to elements of an iterable and combines them into a single result.

It is available in the `functools` module.

### Syntax

```python
from functools import reduce

reduce(function, iterable)
```

### Example: Sum of Numbers

```python
from functools import reduce

numbers = [1, 2, 3, 4, 5]

total = reduce(lambda a, b: a + b, numbers)

print(total)
```

Output:
```text
15
```

### How It Works

```text
Step 1: 1 + 2 = 3
Step 2: 3 + 3 = 6
Step 3: 6 + 4 = 10
Step 4: 10 + 5 = 15
```

## 6. Combining map(), filter() and reduce()

These functions can be combined to process data.

### Example: Sum of Squares of Even Numbers

```python
from functools import reduce

numbers = [1, 2, 3, 4, 5, 6]

even_numbers = filter(lambda x: x % 2 == 0, numbers)

squares = map(lambda x: x * x, even_numbers)

total = reduce(lambda a, b: a + b, squares)

print(total)
```

Output:
```text
56
```

### Execution Flow

1. `filter()` selects even numbers: `[2, 4, 6]`.
2. `map()` squares them: `[4, 16, 36]`.
3. `reduce()` adds them: `56`.

## 7. Iterator Behaviour

`map()` and `filter()` return iterators.

An iterator produces values as they are requested.

Once an iterator is exhausted, it cannot be reused to produce the same values.

### Example

```python
numbers = [10, 20, 30]

result = map(lambda x: x * 2, numbers)

print(list(result))
print(list(result))
```

Output:
```text
[20, 40, 60]
[]
```

The second conversion returns an empty list because the iterator has already been consumed.

## 8. Applications

- Processing large collections of data.
- Filtering records based on conditions.
- Transforming datasets.
- Calculating totals and aggregated values.
- Writing concise data-processing code.

## 9. Common Mistakes

1. Forgetting to convert an iterator when a list is required.
2. Confusing `map()` with `filter()`.
3. Forgetting to import `reduce` from `functools`.
4. Trying to reuse an exhausted iterator.
5. Writing multiple statements inside a lambda function.

## 10. Practice Questions

1. What is functional programming?
2. What is a lambda function?
3. What does `map()` do?
4. What does `filter()` do?
5. Why do we import `reduce` from `functools`?
6. What is the difference between `map()` and `filter()`?
7. Why does an exhausted iterator return no more elements?

## 11. Coding Practice

1. Use `map()` to find the square of every number.
2. Use `filter()` to extract odd numbers.
3. Use `reduce()` to calculate the product of numbers.
4. Find the sum of squares of even numbers using all three functions.
5. Convert a list of names into uppercase using `map()`.