# 2. Advanced Functions

## 1. Variable-Length Arguments — *args

`*args` allows a function to accept multiple positional arguments.

These arguments are collected into a tuple.

### Example

```python
def add(*args):
    print(args)
    print(type(args))

add(10, 20, 30, 40)
```

**Output:**

```text
(10, 20, 30, 40)
<class 'tuple'>
```

### Using *args

```python
def add(*args):
    total = 0

    for num in args:
        total += num

    return total

print(add(10, 20, 30))
```

## 2. Keyword Variable-Length Arguments — **kwargs

`**kwargs` allows a function to accept multiple keyword arguments.

These arguments are collected into a dictionary.

### Example

```python
def display(**kwargs):
    print(kwargs)
    print(type(kwargs))

display(name="Alex", age=21, course="Python")
```

**Output:**

```text
{'name': 'Alex', 'age': 21, 'course': 'Python'}
<class 'dict'>
```

### Using **kwargs

```python
def display(**kwargs):
    for key, value in kwargs.items():
        print(key, ":", value)

display(name="Alex", age=21, course="Python")
```

## 3. Combining Arguments

A function can use positional parameters, `*args`, and `**kwargs` together.

```python
def demo(a, *args, **kwargs):
    print("a:", a)
    print("args:", args)
    print("kwargs:", kwargs)

demo(10, 20, 30, name="Alex", age=21)
```

The general order is:

1. Positional parameters
2. `*args`
3. `**kwargs`

## 4. Lambda Functions

A lambda function is an anonymous function created using the `lambda` keyword.

It can contain a single expression.

### Syntax

```python
lambda arguments: expression
```

### Example

```python
square = lambda x: x * x

print(square(5))
```

**Output:**

```text
25
```

### Multiple Parameters

```python
add = lambda a, b: a + b

print(add(10, 20))
```

## 5. Recursion

Recursion occurs when a function calls itself.

A recursive function generally needs:

- A base case that stops recursion.
- A recursive case that moves toward the base case.

### Example — Factorial

```python
def factorial(n):
    if n == 0:
        return 1

    return n * factorial(n - 1)

print(factorial(5))
```

**Output:**

```text
120
```

### How It Works

`factorial(5)`:

```text
5 * factorial(4)
4 * factorial(3)
3 * factorial(2)
2 * factorial(1)
1 * factorial(0)
```

The base case returns `1`, and the calls unwind to produce `120`.

## 6. Scope — LEGB Rule

Python resolves names using the LEGB rule.

| Scope | Meaning |
|---|---|
| L | Local |
| E | Enclosing |
| G | Global |
| B | Built-in |

### Local

Names defined inside the current function.

### Enclosing

Names defined in an enclosing function.

### Global

Names defined at the module level.

### Built-in

Names provided by Python, such as `len()`, `print()`, and `sum()`.

### Example

```python
x = "global"

def outer():
    x = "enclosing"

    def inner():
        x = "local"
        print(x)

    inner()

outer()
```

## 7. nonlocal Keyword

The `nonlocal` keyword allows a nested function to modify a variable belonging to its enclosing function.

```python
def outer():
    x = 10

    def inner():
        nonlocal x
        x = 20

    inner()
    print(x)

outer()
```

**Output:**

```text
20
```

Without `nonlocal`, assigning to `x` inside `inner()` would create a local variable instead.

## 8. Common Mistakes

- Assuming `*args` creates a list; it creates a tuple.
- Assuming `**kwargs` creates a tuple; it creates a dictionary.
- Forgetting the base case in recursion.
- Confusing `global` and `nonlocal`.
- Writing multiple statements inside a lambda expression; lambda supports a single expression.

## 9. Practice Questions

1. Create a function that accepts any number of arguments using `*args`.
2. Create a function using `**kwargs` to display details.
3. Create a lambda function to calculate the square of a number.
4. Create a recursive function to calculate factorial.
5. Explain the LEGB rule.
6. Demonstrate the difference between `global` and `nonlocal`.

**Mini Challenge:** Create a recursive function that calculates the sum of numbers from 1 to `n`.