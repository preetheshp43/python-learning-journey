# 1. Exception Handling in Python

# 1. Basic try and except
try:
    result = 10 / 0
    print(result)
except ZeroDivisionError:
    print("Cannot divide by zero")


# 2. Handling Multiple Exceptions
try:
    number = int("hello")
    result = 100 / number
    print(result)

except ValueError:
    print("Please enter a valid integer")

except ZeroDivisionError:
    print("Cannot divide by zero")


# 3. Exception with an Error Message
try:
    number = int("Python")

except Exception as error:
    print("Error:", error)


# 4. else Block
try:
    number = int("100")
    result = 100 / number

except ValueError:
    print("Invalid input")

except ZeroDivisionError:
    print("Cannot divide by zero")

else:
    print("Result:", result)


# 5. finally Block
try:
    result = 10 / 2
    print("Result:", result)

except ZeroDivisionError:
    print("Division error")

finally:
    print("Finally block executed")


# 6. raise Keyword
def check_age(age):
    if age < 18:
        raise ValueError("Age must be 18 or above")
    print("Eligible")


try:
    check_age(15)
except ValueError as error:
    print("Error:", error)


# 7. Practical Calculator
try:
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))

    result = num1 / num2

except ValueError:
    print("Please enter valid numbers")

except ZeroDivisionError:
    print("Cannot divide by zero")

else:
    print("Division result:", result)

finally:
    print("Calculator operation completed.")