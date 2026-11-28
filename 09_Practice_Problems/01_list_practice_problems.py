# 1. List Practice Problems


# Problem 1: Find the Largest Element

numbers = [12, 35, 1, 10, 34]

largest = numbers[0]

for num in numbers:
    if num > largest:
        largest = num

print("Largest element:", largest)


# Problem 2: Find the Smallest Element

numbers = [12, 35, 1, 10, 34]

smallest = numbers[0]

for num in numbers:
    if num < smallest:
        smallest = num

print("Smallest element:", smallest)


# Problem 3: Find the Second Largest Distinct Element

numbers = [8, 8, 8, 5, 3]

largest = float("-inf")
second_largest = float("-inf")

for num in numbers:
    if num > largest:
        second_largest = largest
        largest = num

    elif num > second_largest and num != largest:
        second_largest = num

if second_largest == float("-inf"):
    print("No second largest distinct element")
else:
    print("Second largest:", second_largest)


# Problem 4: Count Occurrences of the Largest Element

numbers = [10, 20, 30, 30, 15]

largest = numbers[0]
count = 0

for num in numbers:
    if num > largest:
        largest = num
        count = 1

    elif num == largest:
        count += 1

print("Largest element:", largest)
print("Count:", count)