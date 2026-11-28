# 1. Python Functions — Basics

# 1. Defining and Calling a Function
print("--- Basic Function ---")

def greet():
    print("Hello!")

greet()


# 2. Parameters and Arguments
print("\n--- Parameters and Arguments ---")

def welcome(name):
    print("Welcome", name)

welcome("Alex")


# 3. Multiple Parameters
print("\n--- Multiple Parameters ---")

def add(a, b):
    print("Sum:", a + b)

add(10, 20)


# 4. Return Statement
print("\n--- Return ---")

def multiply(a, b):
    return a * b

result = multiply(5, 4)
print("Result:", result)


# 5. Print vs Return
print("\n--- Print vs Return ---")

def print_add(a, b):
    print(a + b)

def return_add(a, b):
    return a + b

print_result = print_add(10, 20)
return_result = return_add(10, 20)

print("Print result:", print_result)
print("Return result:", return_result)


# 6. Default Parameters
print("\n--- Default Parameters ---")

def greet_user(name="Guest"):
    print("Hello", name)

greet_user()
greet_user("Alex")


# 7. Positional Arguments
print("\n--- Positional Arguments ---")

def display(name, age):
    print("Name:", name)
    print("Age:", age)

display("Alex", 21)


# 8. Keyword Arguments
print("\n--- Keyword Arguments ---")

display(age=21, name="Sam")


# 9. Local Scope
print("\n--- Local Scope ---")

def local_demo():
    x = 10
    print("Local variable:", x)

local_demo()


# 10. Global Scope
print("\n--- Global Scope ---")

x = 100

def global_demo():
    print("Global variable:", x)

global_demo()


# 11. Using global
print("\n--- Global Keyword ---")

value = 10

def change_value():
    global value
    value = 50

change_value()
print("Updated value:", value)


# 12. Mini Challenge — Even or Odd
print("\n--- Mini Challenge ---")

def check_number(num):
    if num % 2 == 0:
        return "Even"
    else:
        return "Odd"

print(check_number(8))
print(check_number(7))