# 1. File Handling in Python

## 1. What is File Handling?

File handling allows Python programs to create, read, write, and modify files stored on a computer.

It helps us store data permanently instead of losing it when the program finishes.

Common file types:
- `.txt` — Text files
- `.csv` — Comma-separated values
- `.json` — Structured data
- `.py` — Python files

## 2. Opening a File

Python provides the built-in `open()` function.

Syntax:

```python
file = open("filename.txt", "mode")
```

Example:

```python
file = open("sample.txt", "r")
```

## 3. File Modes

| Mode | Purpose |
|---|---|
| `r` | Read an existing file |
| `w` | Write; creates or overwrites a file |
| `a` | Append content to a file |
| `x` | Create a new file; fails if it exists |
| `r+` | Read and write |
| `b` | Binary mode modifier |
| `t` | Text mode modifier (default) |

## 4. Reading a File

### read()

Reads the entire file.

```python
file = open("sample.txt", "r")
content = file.read()

print(content)

file.close()
```

### readline()

Reads one line at a time.

```python
file = open("sample.txt", "r")

print(file.readline())
print(file.readline())

file.close()
```

### readlines()

Returns all lines as a list.

```python
file = open("sample.txt", "r")

lines = file.readlines()
print(lines)

file.close()
```

## 5. Writing to a File

The `w` mode creates a file if it doesn't exist and overwrites existing content.

```python
file = open("sample.txt", "w")

file.write("Hello Python!")

file.close()
```

## 6. Appending to a File

The `a` mode adds content to the end of a file without removing existing content.

```python
file = open("sample.txt", "a")

file.write("\nLearning File Handling")

file.close()
```

## 7. Using with Statement

The `with` statement automatically closes the file after the block finishes, even if an exception occurs.

```python
with open("sample.txt", "r") as file:
    content = file.read()
    print(content)
```

This is the recommended approach for most file operations.

## 8. File Pointer

A file pointer indicates the current position in a file.

### tell()

Returns the current file position.

```python
with open("sample.txt", "r") as file:
    print(file.tell())
```

### seek()

Moves the file pointer to a specified position.

```python
with open("sample.txt", "r") as file:
    file.seek(5)
    print(file.read())
```

## 9. Working with File Paths

Python supports relative and absolute file paths.

**Relative path:**

```python
open("sample.txt", "r")
```

**Absolute path:**

```python
open("C:/Users/Public/sample.txt", "r")
```

Use raw strings for Windows paths when writing them with backslashes:

```python
open(r"C:\Users\Public\sample.txt", "r")
```

## 10. Handling File Exceptions

Common file-related exceptions:

- `FileNotFoundError`
- `PermissionError`
- `IsADirectoryError`
- `OSError`

Example:

```python
try:
    with open("unknown.txt", "r") as file:
        print(file.read())

except FileNotFoundError:
    print("File not found")
```

## 11. Advantages of File Handling

1. Permanent data storage.
2. Reading previously stored information.
3. Updating existing data.
4. Managing large amounts of data.
5. Sharing data between programs.

## 12. Common Mistakes

- Forgetting to close a file when not using `with`.
- Using `w` when you intend to preserve existing content.
- Trying to read a file that doesn't exist.
- Using an incorrect file path.
- Forgetting that `read()` moves the file pointer to the end.

## 13. Practice Questions

1. What is file handling?
2. What is the difference between `r`, `w`, and `a` modes?
3. What is the difference between `read()`, `readline()`, and `readlines()`?
4. Why do we use the `with` statement?
5. What is the purpose of `seek()` and `tell()`?
6. What happens when we open an existing file in `w` mode?

## 14. Mini Challenge

Create a simple file-based notes application that:

- Creates a text file.
- Accepts a note from the user.
- Writes the note into the file.
- Appends another note.
- Reads and displays all saved notes.
- Handles `FileNotFoundError` appropriately.