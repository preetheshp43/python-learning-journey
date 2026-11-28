# 3. Functional Programming Practice

from functools import reduce


# Problem 1: Extract Even Numbers

numbers = [1, 2, 3, 4, 5, 6]

even_numbers = list(
    filter(lambda x: x % 2 == 0, numbers)
)

print("Even numbers:", even_numbers)


# Problem 2: Calculate Squares

numbers = [1, 2, 3, 4, 5]

squares = list(
    map(lambda x: x ** 2, numbers)
)

print("Squares:", squares)


# Problem 3: Sum of Squares of Even Numbers

numbers = [1, 2, 3, 4, 5, 6]

even = list(filter(lambda x: x % 2 == 0, numbers))

squares = list(map(lambda x: x ** 2, even))

total = 0

for num in squares:
    total += num

print("\nEven numbers:", even)
print("Squares:", squares)
print("Sum:", total)


# Alternative: Using reduce()

total_using_reduce = reduce(lambda a, b: a + b, squares)

print("Sum using reduce:", total_using_reduce)