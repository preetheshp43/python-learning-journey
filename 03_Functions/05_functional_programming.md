# Functional Programming in Python

## 1. What Is Functional Programming?

Functional programming is a programming approach where we use functions to process and transform data.

Instead of modifying data repeatedly, we often create new results using functions.

Python supports functional programming through:

- Lambda functions
- `map()`
- `filter()`
- `reduce()`
- Higher-order functions

## 2. Lambda Functions

A lambda function is a small anonymous function written in a single expression.

**Syntax:**

```python
lambda arguments: expression
```

Example:

```python
square = lambda x: x * x

print(square(5))
```

**Output:**
```text
25
```

Another example:

```python
add = lambda a, b: a + b

print(add(10, 20))
```

**Output:**
```text
30
```

## 3. map() Function

The `map()` function applies a given function to every element in an iterable.

**Syntax:**

```python
map(function, iterable)
```

Example:

```python
numbers = [1, 2, 3, 4, 5]

squares = list(map(lambda x: x * x, numbers))

print(squares)
```

**Output:**
```text
[1, 4, 9, 16, 25]
```

Explanation:

1. `map()` takes a function and an iterable.
2. It applies the function to every element.
3. It returns a map iterator.
4. `list()` converts the result into a list.

## 4. filter() Function

The `filter()` function selects elements from an iterable based on a condition.

**Syntax:**

```python
filter(function, iterable)
```

Example:

```python
numbers = [1, 2, 3, 4, 5, 6]

even = list(filter(lambda x: x % 2 == 0, numbers))

print(even)
```

**Output:**
```text
[2, 4, 6]
```

Explanation:

- The lambda function checks whether a number is even.
- `filter()` keeps only elements for which the condition returns `True`.
- `list()` converts the filter iterator into a list.

## 5. reduce() Function

The `reduce()` function applies a function cumulatively to the elements of an iterable and produces a single result.

It is available in the `functools` module.

**Syntax:**

```python
from functools import reduce

reduce(function, iterable)
```

Example:

```python
from functools import reduce

numbers = [1, 2, 3, 4, 5]

total = reduce(lambda a, b: a + b, numbers)

print(total)
```

**Output:**
```text
15
```

Explanation:

The operation happens step by step:

```text
1 + 2 = 3
3 + 3 = 6
6 + 4 = 10
10 + 5 = 15
```

The final result is `15`.

## 6. Difference Between map(), filter(), and reduce()

| Function | Purpose | Result |
|---|---|---|
| `map()` | Transforms every element | Iterator |
| `filter()` | Selects elements based on a condition | Iterator |
| `reduce()` | Combines elements into one result | Single accumulated value |

## 7. Combining map(), filter(), and reduce()

We can combine these functions to perform multiple operations.

Example: Find even numbers, calculate their squares, and calculate their sum.

```python
from functools import reduce

numbers = [1, 2, 3, 4, 5, 6]

even_numbers = list(filter(lambda x: x % 2 == 0, numbers))

squares = list(map(lambda x: x * x, even_numbers))

total = reduce(lambda a, b: a + b, squares)

print("Even numbers:", even_numbers)
print("Squares:", squares)
print("Total:", total)
```

**Output:**
```text
Even numbers: [2, 4, 6]
Squares: [4, 16, 36]
Total: 56
```

## 8. Important Concept: Iterators

Both `map()` and `filter()` return iterators rather than ordinary lists.

Example:

```python
numbers = [1, 2, 3, 4]

result = map(lambda x: x * 2, numbers)

print(result)
print(list(result))
```

The first print displays a map object. The second converts it into a list.

**Important:** Iterators are consumed as we iterate over them. Once exhausted, they cannot be reused without creating a new iterator.

## 9. Real-World Applications

Functional programming is useful for:

- Processing large collections of data.
- Filtering records based on conditions.
- Transforming datasets.
- Calculating totals and summaries.
- Writing reusable data-processing logic.

## 10. Common Mistakes

1. Forgetting to convert `map()` or `filter()` results when a list is required.
2. Using `reduce()` without importing it from `functools`.
3. Confusing `map()` with `filter()`.
4. Trying to reuse an iterator after it has been exhausted.
5. Writing complicated lambda expressions instead of normal functions.

## 11. Practice Questions

1. Use `map()` to calculate the cube of every number in a list.
2. Use `filter()` to select numbers greater than 10.
3. Use `reduce()` to calculate the product of all numbers.
4. Filter odd numbers and calculate their squares.
5. Find the sum of squares of all even numbers in a list.

## Key Takeaway

- `map()` transforms elements.
- `filter()` selects elements.
- `reduce()` combines elements into one result.

These functions help us write concise and reusable data-processing programs.