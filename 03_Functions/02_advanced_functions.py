# 2. Advanced Functions

# 1. Variable-Length Arguments (*args)
print("--- *args ---")

def add(*args):
    print("Arguments:", args)
    print("Type:", type(args))

    total = 0
    for num in args:
        total += num

    return total

print("Total:", add(10, 20, 30, 40))


# 2. Keyword Variable-Length Arguments (**kwargs)
print("\n--- **kwargs ---")

def display(**kwargs):
    print("Arguments:", kwargs)
    print("Type:", type(kwargs))

    for key, value in kwargs.items():
        print(key, ":", value)

display(name="Alex", age=21, course="Python")


# 3. Combining Arguments
print("\n--- Combining Arguments ---")

def demo(a, *args, **kwargs):
    print("a:", a)
    print("args:", args)
    print("kwargs:", kwargs)

demo(10, 20, 30, name="Alex", age=21)


# 4. Lambda Functions
print("\n--- Lambda Functions ---")

square = lambda x: x * x
add = lambda a, b: a + b

print("Square:", square(5))
print("Addition:", add(10, 20))


# 5. Recursion
print("\n--- Recursion ---")

def factorial(n):
    if n == 0:
        return 1

    return n * factorial(n - 1)

print("Factorial:", factorial(5))


# 6. LEGB Scope Rule
print("\n--- LEGB Scope ---")

x = "Global"

def outer():
    x = "Enclosing"

    def inner():
        x = "Local"
        print("Inner:", x)

    inner()
    print("Outer:", x)

outer()
print("Global:", x)


# 7. global Keyword
print("\n--- Global Keyword ---")

value = 10

def change_global():
    global value
    value = 50

change_global()
print("Updated global value:", value)


# 8. nonlocal Keyword
print("\n--- Nonlocal Keyword ---")

def outer_function():
    number = 10

    def inner_function():
        nonlocal number
        number = 20

    inner_function()
    print("Updated enclosing variable:", number)

outer_function()


# 9. Mini Challenge — Recursive Sum
print("\n--- Recursive Sum ---")

def recursive_sum(n):
    if n == 0:
        return 0

    return n + recursive_sum(n - 1)

print("Sum:", recursive_sum(5))