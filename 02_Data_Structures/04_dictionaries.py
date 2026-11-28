
# 4. Python Dictionaries

# 1. Creating a Dictionary
student = {
    "name": "Alex",
    "age": 21,
    "course": "AIML"
}

print("Student:", student)


# 2. Accessing Values
print("\n--- Accessing Values ---")
print(student["name"])
print(student["age"])
print(student.get("course"))
print(student.get("grade", "Not Available"))


# 3. Adding and Updating
print("\n--- Adding and Updating ---")

student["city"] = "Mysuru"
student["age"] = 22

print(student)

student.update({"grade": "A", "age": 23})
print("After update:", student)


# 4. Removing Elements
print("\n--- Removing Elements ---")

removed = student.pop("grade")
print("Removed value:", removed)

last_item = student.popitem()
print("Last inserted item:", last_item)

del student["course"]
print("After del:", student)

temporary = {"a": 1, "b": 2}
temporary.clear()
print("After clear:", temporary)


# 5. Dictionary Methods
print("\n--- Dictionary Methods ---")

details = {"name": "Alex", "age": 21}

print("Keys:", details.keys())
print("Values:", details.values())
print("Items:", details.items())


# 6. Looping Through Dictionaries
print("\n--- Looping ---")

for key in details:
    print("Key:", key)

for value in details.values():
    print("Value:", value)

for key, value in details.items():
    print(key, ":", value)


# 7. Membership Testing
print("\n--- Membership ---")

print("name" in details)
print("Alex" in details)
print("Alex" in details.values())


# 8. Nested Dictionaries
print("\n--- Nested Dictionaries ---")

students = {
    "student1": {"name": "Alex", "age": 21},
    "student2": {"name": "Sam", "age": 22}
}

print(students["student1"]["name"])
print(students["student2"]["age"])


# 9. Dictionary Comprehension
print("\n--- Dictionary Comprehension ---")

squares = {x: x**2 for x in range(1, 6)}
print(squares)


# 10. Mini Challenge
print("\n--- Mini Challenge ---")

products = {
    "Laptop": 50000,
    "Mouse": 500,
    "Keyboard": 1500
}

total_price = sum(products.values())

print("Products:", products)
print("Total Price:", total_price)
