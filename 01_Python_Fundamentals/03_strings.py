
# 3. Python Strings and String Methods

# 1. String Creation
text = "Python Programming"
print(text)
print(type(text))


# 2. Positive Indexing
print("\n--- Positive Indexing ---")
print(text[0])
print(text[1])
print(text[5])


# 3. Negative Indexing
print("\n--- Negative Indexing ---")
print(text[-1])
print(text[-2])


# 4. String Slicing
print("\n--- String Slicing ---")
print(text[0:6])
print(text[:6])
print(text[7:])
print(text[::2])
print(text[::-1])


# 5. String Concatenation
print("\n--- Concatenation ---")
first = "Hello"
second = "Python"
print(first + " " + second)


# 6. String Repetition
print("\n--- Repetition ---")
print("Python " * 3)


# 7. String Immutability
print("\n--- Immutability ---")
language = "Python"
language = "J" + language[1:]
print(language)


# 8. String Methods
print("\n--- String Methods ---")
message = "  welcome to python  "

print(message.upper())
print(message.lower())
print(message.capitalize())
print(message.title())
print(message.strip())
print(message.replace("python", "programming"))
print(message.split())


# 9. Join Method
print("\n--- Join ---")
words = ["Learn", "Python", "Programming"]
print(" ".join(words))


# 10. Find and Count
print("\n--- Find and Count ---")
sentence = "Python is easy. Python is powerful."

print(sentence.find("easy"))
print(sentence.count("Python"))


# 11. String Checking Methods
print("\n--- String Checking ---")
print("Python".isalpha())
print("12345".isdigit())
print("Python123".isalnum())
print("Python".startswith("Py"))
print("Python".endswith("on"))


# 12. String Formatting
print("\n--- String Formatting ---")
name = "Alex"
age = 21

print(f"My name is {name} and I am {age} years old.")
print("Name: {}, Age: {}".format(name, age))


# 13. Escape Characters
print("\n--- Escape Characters ---")
print("Hello\nPython")
print("Hello\tPython")


# 14. Membership Operators
print("\n--- Membership ---")
text = "Python Programming"

print("Python" in text)
print("Java" not in text)


# 15. Practical Text Processing
print("\n--- Text Processing ---")
message = "   welcome to python programming   "

cleaned = message.strip()
formatted = cleaned.title()

print("Cleaned:", cleaned)
print("Formatted:", formatted)
print("Length:", len(cleaned))
