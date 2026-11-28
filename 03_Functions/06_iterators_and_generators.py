# 6. Iterators and Generators in Python


# 1. Creating an Iterator

numbers = [10, 20, 30, 40, 50]

iterator = iter(numbers)

print("--- Iterator ---")
print(next(iterator))
print(next(iterator))
print(next(iterator))


# 2. StopIteration Exception

numbers = [100, 200]

iterator = iter(numbers)

print("\n--- StopIteration ---")

try:
    print(next(iterator))
    print(next(iterator))
    print(next(iterator))
except StopIteration:
    print("No more elements")


# 3. Custom Iterator

class MyNumbers:
    def __init__(self):
        self.number = 1

    def __iter__(self):
        return self

    def __next__(self):
        if self.number <= 5:
            value = self.number
            self.number += 1
            return value
        else:
            raise StopIteration


print("\n--- Custom Iterator ---")

numbers = MyNumbers()

for num in numbers:
    print(num)


# 4. Basic Generator

def generate_numbers():
    yield 10
    yield 20
    yield 30


print("\n--- Basic Generator ---")

result = generate_numbers()

print(next(result))
print(next(result))
print(next(result))


# 5. Generator with a Loop

def square_numbers():
    for num in range(1, 6):
        yield num * num


print("\n--- Square Generator ---")

for value in square_numbers():
    print(value)


# 6. Generator Execution Flow

def demo():
    print("Starting")
    yield 1

    print("Resuming")
    yield 2

    print("Finished")


print("\n--- Generator Flow ---")

result = demo()

print(next(result))
print(next(result))


# 7. Generator Expression

squares = (x * x for x in range(1, 6))

print("\n--- Generator Expression ---")
print(next(squares))
print(next(squares))
print(next(squares))


# 8. Fibonacci Generator

def fibonacci(n):
    a, b = 0, 1

    for _ in range(n):
        yield a
        a, b = b, a + b


print("\n--- Fibonacci Generator ---")

for num in fibonacci(10):
    print(num)


# 9. Memory-Efficient Generator

def large_numbers():
    for num in range(1000000):
        yield num


print("\n--- Large Number Generator ---")

numbers = large_numbers()

print(next(numbers))
print(next(numbers))
print(next(numbers))