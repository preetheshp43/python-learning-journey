# 5. Functional Programming in Python

from functools import reduce

# 1. Lambda Functions

square = lambda x: x * x
add = lambda a, b: a + b

print("--- Lambda Functions ---")
print("Square:", square(5))
print("Addition:", add(10, 20))


# 2. map() Function

numbers = [1, 2, 3, 4, 5]

squares = list(map(lambda x: x * x, numbers))

print("\n--- map() ---")
print("Original:", numbers)
print("Squares:", squares)


# 3. filter() Function

numbers = [1, 2, 3, 4, 5, 6]

even_numbers = list(filter(lambda x: x % 2 == 0, numbers))

print("\n--- filter() ---")
print("Even Numbers:", even_numbers)


# 4. reduce() Function

numbers = [1, 2, 3, 4, 5]

total = reduce(lambda a, b: a + b, numbers)

print("\n--- reduce() ---")
print("Total:", total)


# 5. Combining map(), filter(), and reduce()

numbers = [1, 2, 3, 4, 5, 6]

even = list(filter(lambda x: x % 2 == 0, numbers))

squares = list(map(lambda x: x * x, even))

sum_of_squares = reduce(lambda a, b: a + b, squares)

print("\n--- Combined Operations ---")
print("Even Numbers:", even)
print("Squares:", squares)
print("Sum of Squares:", sum_of_squares)


# 6. Product of All Numbers

numbers = [2, 3, 4, 5]

product = reduce(lambda a, b: a * b, numbers)

print("\nProduct:", product)


# 7. Iterator Behaviour

numbers = [10, 20, 30]

result = map(lambda x: x * 2, numbers)

print("\n--- Iterator Behaviour ---")
print("First Conversion:", list(result))
print("Second Conversion:", list(result))