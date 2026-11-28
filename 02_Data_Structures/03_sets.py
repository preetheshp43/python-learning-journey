
# 3. Python Sets

# 1. Creating Sets
numbers = {10, 20, 30, 40}
fruits = {"apple", "banana", "mango"}

print("Numbers:", numbers)
print("Fruits:", fruits)


# 2. Empty Set
empty_set = set()
print("\nEmpty Set:", empty_set)
print("Type:", type(empty_set))


# 3. Removing Duplicates
values = {10, 20, 10, 30, 20}
print("\nUnique Values:", values)


# 4. Adding Elements
print("\n--- Adding Elements ---")

numbers.add(50)
print("After add:", numbers)

numbers.update([60, 70, 80])
print("After update:", numbers)


# 5. Removing Elements
print("\n--- Removing Elements ---")

numbers.remove(20)
print("After remove:", numbers)

numbers.discard(100)
print("After discard:", numbers)

removed = numbers.pop()
print("Popped Element:", removed)
print("After pop:", numbers)


# 6. Set Operations
print("\n--- Set Operations ---")

A = {1, 2, 3, 4}
B = {3, 4, 5, 6}

print("Union:", A | B)
print("Intersection:", A & B)
print("Difference:", A - B)
print("Symmetric Difference:", A ^ B)


# 7. Set Relationship Methods
print("\n--- Set Relationships ---")

X = {1, 2, 3}
Y = {1, 2}
Z = {5, 6}

print("Subset:", Y.issubset(X))
print("Superset:", X.issuperset(Y))
print("Disjoint:", X.isdisjoint(Z))


# 8. Membership Testing
print("\n--- Membership ---")

print("apple" in fruits)
print("orange" not in fruits)


# 9. Mini Challenge
print("\n--- Mini Challenge ---")

list1 = [1, 2, 3, 4, 5]
list2 = [4, 5, 6, 7, 8]

set1 = set(list1)
set2 = set(list2)

common_elements = set1 & set2

print("First Set:", set1)
print("Second Set:", set2)
print("Common Elements:", common_elements)
