
# 2. Python Operators

# 1. Arithmetic Operators
print("--- Arithmetic Operators ---")

a = 10
b = 3

print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)
print("Floor Division:", a // b)
print("Modulus:", a % b)
print("Exponentiation:", a ** b)


# 2. Comparison Operators
print("\n--- Comparison Operators ---")

x = 10
y = 20

print(x == y)
print(x != y)
print(x > y)
print(x < y)
print(x >= y)
print(x <= y)


# 3. Logical Operators
print("\n--- Logical Operators ---")

age = 22
has_id = True

print(age >= 18 and has_id)
print(age >= 18 or has_id)
print(not has_id)


# 4. Assignment Operators
print("\n--- Assignment Operators ---")

number = 10

number += 5
print("After += :", number)

number -= 2
print("After -= :", number)

number *= 2
print("After *= :", number)

number /= 2
print("After /= :", number)


# 5. Membership Operators
print("\n--- Membership Operators ---")

languages = ["Python", "Java", "C++"]

print("Python" in languages)
print("JavaScript" not in languages)


# 6. Identity Operators
print("\n--- Identity Operators ---")

list1 = [10, 20, 30]
list2 = list1
list3 = [10, 20, 30]

print(list1 is list2)
print(list1 is list3)
print(list1 == list3)
print(list1 is not list3)


# 7. Bitwise Operators
print("\n--- Bitwise Operators ---")

a = 5
b = 3

print("AND:", a & b)
print("OR:", a | b)
print("XOR:", a ^ b)
print("NOT:", ~a)
print("Left Shift:", a << 1)
print("Right Shift:", a >> 1)


# 8. Operator Precedence
print("\n--- Operator Precedence ---")

result1 = 10 + 5 * 2
result2 = (10 + 5) * 2
result3 = 10 + 5 * 2 ** 2

print(result1)
print(result2)
print(result3)
