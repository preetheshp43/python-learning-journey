# 4. Iterators and Generators in Python


# 1. Creating an Iterator Using iter() and next()

numbers = [10, 20, 30]

iterator = iter(numbers)

print("--- Basic Iterator ---")
print(next(iterator))
print(next(iterator))
print(next(iterator))


# 2. Handling StopIteration

numbers = [10, 20]

iterator = iter(numbers)

print("\n--- StopIteration ---")

try:
    print(next(iterator))
    print(next(iterator))
    print(next(iterator))
except StopIteration:
    print("No more elements")


# 3. Custom Iterator

class Count:
    def __init__(self, limit):
        self.limit = limit
        self.current = 1

    def __iter__(self):
        return self

    def __next__(self):
        if self.current <= self.limit:
            value = self.current
            self.current += 1
            return value

        raise StopIteration


print("\n--- Custom Iterator ---")

counter = Count(5)

for num in counter:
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


# 5. Understanding yield Execution Flow

def demo():
    print("Start")
    yield 10

    print("Middle")
    yield 20

    print("End")


print("\n--- Yield Execution Flow ---")

result = demo()

print(next(result))
print(next(result))


# 6. Generator Expression

print("\n--- Generator Expression ---")

squares = (x * x for x in range(5))

for value in squares:
    print(value)


# 7. Fibonacci Generator

def fibonacci(limit):
    a, b = 0, 1

    for _ in range(limit):
        yield a
        a, b = b, a + b


print("\n--- Fibonacci Generator ---")

for num in fibonacci(7):
    print(num)


# 8. Memory-Efficient Generator

def large_numbers():
    for num in range(1, 1000001):
        yield num


print("\n--- Large Generator ---")

numbers = large_numbers()

print(next(numbers))
print(next(numbers))
print(next(numbers))