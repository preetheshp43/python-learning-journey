# 1. Python Functions — Basics

## 1. What is a Function?

A function is a reusable block of code designed to perform a particular task.

Functions help us:
- Reuse code.
- Reduce repetition.
- Organize programs.
- Make code easier to maintain.

## 2. Defining and Calling a Function

We use the `def` keyword to define a function.

### Syntax

```python
def function_name():
    statements
```

### Example

```python
def greet():
    print("Hello!")

greet()
```

**Output:**

```text
Hello!
```

- `def` defines the function.
- `greet` is the function name.
- `()` contains parameters, if any.
- The indented block contains the function's body.
- `greet()` calls the function.

Defining a function doesn't automatically execute its body. It runs when the function is called.

## 3. Parameters and Arguments

Parameters are variables declared in the function definition.

Arguments are the actual values passed when calling the function.

```python
def greet(name):
    print("Hello", name)

greet("Alex")
```

Here:
- `name` is a parameter.
- `"Alex"` is an argument.

## 4. Multiple Parameters

A function can accept multiple parameters.

```python
def add(a, b):
    print(a + b)

add(10, 20)
```

**Output:**

```text
30
```

## 5. Return Statement

The `return` statement sends a result back to the caller.

```python
def add(a, b):
    return a + b

result = add(10, 20)
print(result)
```

**Output:**

```text
30
```

When a `return` statement executes, the function exits and returns the specified value.

## 6. Print vs Return

### Print

`print()` displays something on the screen.

```python
def add(a, b):
    print(a + b)

result = add(10, 20)
print(result)
```

**Output:**

```text
30
None
```

The function displays `30`, but it doesn't return a value. Therefore, `result` is `None`.

### Return

```python
def add(a, b):
    return a + b

result = add(10, 20)
print(result)
```

**Output:**

```text
30
```

The returned value can be stored, reused, or passed to another function.

## 7. Default Parameters

Default parameters provide a value when an argument isn't supplied.

```python
def greet(name="Guest"):
    print("Hello", name)

greet()
greet("Alex")
```

**Output:**

```text
Hello Guest
Hello Alex
```

If an argument isn't provided, the default value is used.

## 8. Positional Arguments

Positional arguments are assigned to parameters based on their position.

```python
def display(name, age):
    print(name, age)

display("Alex", 21)
```

The first argument is assigned to `name`, and the second to `age`.

## 9. Keyword Arguments

Keyword arguments are passed using parameter names.

```python
def display(name, age):
    print(name, age)

display(age=21, name="Alex")
```

Keyword arguments allow us to specify values by name, so the order can differ.

## 10. Local and Global Scope

### Local Variables

A variable created inside a function is generally local to that function.

```python
def demo():
    x = 10
    print(x)

demo()
```

The local variable `x` is available inside the function.

### Global Variables

A variable defined outside functions belongs to the global scope.

```python
x = 100

def demo():
    print(x)

demo()
```

The function can access the global variable `x`.

### Using global

The `global` keyword allows a function to rebind a global variable.

```python
x = 10

def change():
    global x
    x = 20

change()
print(x)
```

**Output:**

```text
20
```

## 11. Common Mistakes

- Defining a function but forgetting to call it.
- Forgetting indentation.
- Confusing parameters with arguments.
- Using `print()` when the function needs to return a value.
- Forgetting that a function without an explicit return value returns `None`.
- Trying to access a local variable outside its function.

## 12. Practice Questions

1. Create a function that prints a greeting.
2. Create a function that accepts two numbers and prints their sum.
3. Create a function that returns the square of a number.
4. Create a function with a default parameter.
5. Create a function using keyword arguments.
6. Explain the difference between `print()` and `return`.
7. Create a function that accesses a global variable.

**Mini Challenge:** Create a function that accepts a number and returns whether it is even or odd.