
# 1. Python Lists

# 1. Creating Lists
fruits = ["apple", "banana", "mango"]
print("Fruits:", fruits)


# 2. Accessing Elements
print("\n--- Indexing ---")
print(fruits[0])
print(fruits[-1])


# 3. List Slicing
numbers = [10, 20, 30, 40, 50]

print("\n--- Slicing ---")
print(numbers[1:4])
print(numbers[:3])
print(numbers[2:])
print(numbers[::-1])


# 4. Modifying Elements
print("\n--- Modifying ---")
fruits[1] = "orange"
print(fruits)


# 5. Adding Elements
print("\n--- Adding Elements ---")

numbers.append(60)
print("Append:", numbers)

numbers.insert(1, 15)
print("Insert:", numbers)

numbers.extend([70, 80])
print("Extend:", numbers)


# 6. Removing Elements
print("\n--- Removing Elements ---")

numbers.remove(30)
print("Remove:", numbers)

removed = numbers.pop()
print("Popped:", removed)
print("After pop:", numbers)

del numbers[0]
print("After del:", numbers)

# Demonstrating clear()
temporary = [1, 2, 3]
temporary.clear()
print("After clear:", temporary)


# 7. Useful List Methods
print("\n--- List Methods ---")

values = [10, 20, 10, 30, 40]

print("Index:", values.index(20))
print("Count:", values.count(10))

values.sort()
print("Sorted:", values)

values.reverse()
print("Reversed:", values)


# 8. Built-in Functions
print("\n--- Built-in Functions ---")

scores = [40, 10, 30, 20]

print("Length:", len(scores))
print("Maximum:", max(scores))
print("Minimum:", min(scores))
print("Sum:", sum(scores))
print("Sorted copy:", sorted(scores))


# 9. Aliasing
print("\n--- Aliasing ---")

a = [1, 2, 3]
b = a

b.append(4)

print("a:", a)
print("b:", b)


# 10. Copying
print("\n--- Copying ---")

x = [1, 2, 3]
y = x.copy()

y.append(4)

print("x:", x)
print("y:", y)


# 11. Even Number Challenge
print("\n--- Even Numbers ---")

numbers = [1, 2, 3, 4, 5, 6, 7, 8]

even_numbers = []

for num in numbers:
    if num % 2 == 0:
        even_numbers.append(num)

print("Original:", numbers)
print("Even numbers:", even_numbers)
