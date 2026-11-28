
# 2. Python Tuples

# 1. Creating Tuples
numbers = (10, 20, 30, 40, 50)
fruits = ("apple", "banana", "mango")
mixed = (10, "Python", 3.5, True)

print("Numbers:", numbers)
print("Fruits:", fruits)
print("Mixed:", mixed)


# 2. Single Element Tuple
single = (10,)
print("\nSingle Element:", single)
print("Type:", type(single))


# 3. Accessing Elements
print("\n--- Indexing ---")
print(numbers[0])
print(numbers[2])
print(numbers[-1])


# 4. Tuple Slicing
print("\n--- Slicing ---")
print(numbers[1:4])
print(numbers[:3])
print(numbers[2:])
print(numbers[::-1])


# 5. Tuple Immutability
print("\n--- Immutability ---")

# This would raise TypeError:
# numbers[0] = 100

# Creating a new tuple instead
updated_numbers = (100,) + numbers[1:]
print("Original:", numbers)
print("Updated:", updated_numbers)


# 6. Tuple Methods
print("\n--- Tuple Methods ---")

values = (10, 20, 10, 30, 10)

print("Count:", values.count(10))
print("Index:", values.index(30))


# 7. Tuple Packing
print("\n--- Packing ---")

student = "Alex", 21, "AIML"
print(student)


# 8. Tuple Unpacking
print("\n--- Unpacking ---")

name, age, course = student

print("Name:", name)
print("Age:", age)
print("Course:", course)


# 9. Tuple Operations
print("\n--- Tuple Operations ---")

a = (1, 2, 3)
b = (4, 5)

print("Concatenation:", a + b)
print("Repetition:", a * 2)
print("Membership:", 2 in a)
print("Length:", len(a))


# 10. Mini Challenge
print("\n--- Mini Challenge ---")

data = (10, 20, 30, 40, 50)

a, b, c, d, e = data

total = a + b + c + d + e

print("Unpacked values:", a, b, c, d, e)
print("Total:", total)
