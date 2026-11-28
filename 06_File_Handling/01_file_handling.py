# 1. File Handling in Python

# 1. Writing to a File
with open("sample.txt", "w") as file:
    file.write("Hello Python!\n")
    file.write("Learning File Handling.")

print("File created and data written.")


# 2. Reading the Entire File
with open("sample.txt", "r") as file:
    content = file.read()
    print("\n--- read() ---")
    print(content)


# 3. Reading One Line at a Time
with open("sample.txt", "r") as file:
    print("\n--- readline() ---")
    print(file.readline())
    print(file.readline())


# 4. Reading All Lines as a List
with open("sample.txt", "r") as file:
    lines = file.readlines()
    print("\n--- readlines() ---")
    print(lines)


# 5. Appending to a File
with open("sample.txt", "a") as file:
    file.write("\nPython makes file handling easy.")

print("\nData appended successfully.")


# 6. File Pointer: tell() and seek()
with open("sample.txt", "r") as file:
    print("\n--- File Pointer ---")
    print("Initial position:", file.tell())

    file.read(5)
    print("Position after reading 5 characters:", file.tell())

    file.seek(0)
    print("Position after seek(0):", file.tell())


# 7. Handling File Exceptions
try:
    with open("unknown.txt", "r") as file:
        print(file.read())

except FileNotFoundError:
    print("\nError: File not found.")


# 8. Practical Notes Application
with open("notes.txt", "w") as file:
    file.write("Learn Python\n")

with open("notes.txt", "a") as file:
    file.write("Practice coding daily\n")

with open("notes.txt", "r") as file:
    print("\n--- Saved Notes ---")
    print(file.read())