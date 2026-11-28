# 3. Functional Programming Practice

This file documents functional programming exercises attempted during the Python learning journey.

## Problem 1: Extract Even Numbers

**Status:** Practised

### Problem
Given a list of numbers, extract only the even numbers using `filter()`.

Example:

```python
numbers = [1, 2, 3, 4, 5, 6]
```

Expected output:

```text
[2, 4, 6]
```

### Concepts Used
- `filter()`
- Lambda functions
- Modulus operator

## Problem 2: Calculate Squares

**Status:** Practised

### Problem
Use `map()` to calculate the square of each number in a list.

Example:

```python
numbers = [1, 2, 3, 4, 5]
```

Expected output:

```text
[1, 4, 9, 16, 25]
```

### Concepts Used
- `map()`
- Lambda functions

## Problem 3: Sum of Squares of Even Numbers

**Status:** Practised

### Problem
1. Extract even numbers using `filter()`.
2. Calculate their squares using `map()`.
3. Calculate the total using a loop.

Example:

```python
numbers = [1, 2, 3, 4, 5, 6]
```

Expected result:

```text
Even numbers: [2, 4, 6]
Squares: [4, 16, 36]
Sum: 56
```

### Concepts Used
- `filter()`
- `map()`
- Lambda functions
- Lists
- Loops
- Accumulator variables

## Learning Notes

The processing sequence is:

```text
Original List
     |
   filter()
     |
 Even Numbers
     |
    map()
     |
   Squares
     |
    reduce() / Loop
     |
     Total
```

This exercise demonstrates how multiple functional programming techniques can be combined to process data.
