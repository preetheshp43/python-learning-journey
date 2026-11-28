
# 1. Variables and Data Types

# Integer
age = 21

# Float
price = 99.50

# String
name = "Alex"

# Boolean
is_student = True

# Complex
number = 3 + 5j

# None
result = None


# Display values
print("Name:", name)
print("Age:", age)
print("Price:", price)
print("Is Student:", is_student)
print("Complex Number:", number)
print("Result:", result)


# Check data types
print("\n--- Data Types ---")

print(type(name))
print(type(age))
print(type(price))
print(type(is_student))
print(type(number))
print(type(result))


# Type Conversion
print("\n--- Type Conversion ---")

number_string = "100"
converted_integer = int(number_string)

integer_value = 25
converted_float = float(integer_value)

print(converted_integer, type(converted_integer))
print(converted_float, type(converted_float))


# Dynamic Typing
print("\n--- Dynamic Typing ---")

value = 100
print(value, type(value))

value = "Python"
print(value, type(value))
