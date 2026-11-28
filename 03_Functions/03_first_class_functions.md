# First-Class Functions in Python

## 1. What Are First-Class Functions?

In Python, functions are treated as first-class objects.

This means we can use functions just like other values, such as integers, strings, and lists.

We can:

- Assign a function to a variable.
- Pass a function as an argument to another function.
- Return a function from another function.
- Store functions inside data structures.

## 2. Assigning a Function to a Variable

We can assign a function to another variable without calling it.

```python
def greet():
    print("Hello!")

message = greet

message()
```

**Output:**
```text
Hello!
```

Here:
- `greet` refers to the function.
- `message = greet` assigns the function to another variable.
- `message()` calls that function.

Remember:

- `greet` means the function itself.
- `greet()` means execute the function.

## 3. Passing a Function as an Argument

We can pass one function into another function.

```python
def greet():
    print("Hello, welcome!")

def execute(func):
    func()

execute(greet)
```

**Output:**
```text
Hello, welcome!
```

Explanation:

1. `greet` is passed as an argument to `execute()`.
2. The parameter `func` receives the function.
3. `func()` executes the received function.

This is useful when we want to make functions reusable and flexible.

## 4. Returning a Function

A function can also return another function.

```python
def outer():
    def inner():
        print("Inside inner function")

    return inner

result = outer()
result()
```

**Output:**
```text
Inside inner function
```

Explanation:

- `inner()` is defined inside `outer()`.
- `return inner` returns the function itself.
- `result` stores the returned function.
- `result()` executes it.

## 5. Functions as Data

Since functions are first-class objects, we can store them in lists and dictionaries.

### Example: Functions in a List

```python
def add(a, b):
    return a + b

def multiply(a, b):
    return a * b

operations = [add, multiply]

print(operations[0](5, 3))
print(operations[1](5, 3))
```

**Output:**
```text
8
15
```

## 6. Real-World Applications

First-class functions are useful in:

- Decorators
- Callback functions
- Event handling
- Functional programming
- Flexible and reusable program design

## 7. Common Mistakes

### Mistake 1: Calling instead of passing

```python
execute(greet())
```

This executes `greet()` immediately and passes its return value.

Correct:

```python
execute(greet)
```

### Mistake 2: Returning a function call instead of the function

```python
return inner()
```

This executes `inner()` immediately and returns its result.

```python
return inner
```

This returns the function itself.

## 8. Practice Questions

1. Create a function and assign it to another variable. Call it using the new variable.
2. Create two functions and pass one of them as an argument to another function.
3. Create an outer function that returns an inner function.
4. Store three functions in a list and execute each one.
5. Create a calculator where an operation function is passed as an argument.

## Key Takeaway

A function in Python is not just something we call. It is also an object that can be stored, passed, and returned like other values.