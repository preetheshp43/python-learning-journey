# 2. Python Operators

## 2.1 What are Operators?

Operators are special symbols or keywords used to perform operations on variables and values.

Python provides different categories of operators to perform mathematical calculations, comparisons, logical operations, and more.

## 2.2 Arithmetic Operators

Arithmetic operators are used to perform mathematical calculations.

| Operator | Name | Description |
|---|---|---|
| `+` | Addition | Adds two values |
| `-` | Subtraction | Subtracts one value from another |
| `*` | Multiplication | Multiplies two values |
| `/` | Division | Performs division and returns a float |
| `//` | Floor Division | Returns the quotient rounded down |
| `%` | Modulus | Returns the remainder |
| `**` | Exponentiation | Raises a value to a power |

### Example

```python
a = 10
b = 3

print(a + b)
print(a - b)
print(a * b)
print(a / b)
print(a // b)
print(a % b)
print(a ** b)
```

### Output

```text
13
7
30
3.3333333333333335
3
1
1000
```

### Important: Difference between `/` and `//`

- `/` returns the normal division result.
- `//` returns the floor of the division result.

```python
print(10 / 3)   # 3.3333333333333335
print(10 // 3)  # 3
print(-10 // 3) # -4
```

**Note:** Floor division rounds down towards negative infinity, not simply towards zero.

---

## 2.3 Comparison Operators

Comparison operators compare two values and return a Boolean result: `True` or `False`.

| Operator | Meaning |
|---|---|
| `==` | Equal to |
| `!=` | Not equal to |
| `>` | Greater than |
| `<` | Less than |
| `>=` | Greater than or equal to |
| `<=` | Less than or equal to |

### Example

```python
a = 10
b = 20

print(a == b)
print(a != b)
print(a > b)
print(a < b)
print(a >= b)
print(a <= b)
```

### Output

```text
False
True
False
True
False
True
```

### Practical Use

Comparison operators are commonly used in conditions, login validation, eligibility checks, and decision-making.

```python
age = 21

print(age >= 18)
```

Output:

```text
True
```

---

## 2.4 Logical Operators

Logical operators combine or reverse Boolean conditions.

Python provides three logical operators:

| Operator | Description |
|---|---|
| `and` | True if both conditions are true |
| `or` | True if at least one condition is true |
| `not` | Reverses the Boolean result |

### Example

```python
age = 22
has_id = True

print(age >= 18 and has_id)
print(age >= 18 or has_id)
print(not has_id)
```

### Output

```text
True
True
False
```

### Truth Table

**AND**

| A | B | Result |
|---|---|---|
| True | True | True |
| True | False | False |
| False | True | False |
| False | False | False |

**OR**

| A | B | Result |
|---|---|---|
| True | True | True |
| True | False | True |
| False | True | True |
| False | False | False |

**NOT**

| A | Result |
|---|---|
| True | False |
| False | True |

---

## 2.5 Assignment Operators

Assignment operators assign values to variables or update their existing values.

| Operator | Example | Equivalent operation |
|---|---|---|
| `=` | `x = 10` | Assign 10 |
| `+=` | `x += 5` | `x = x + 5` |
| `-=` | `x -= 5` | `x = x - 5` |
| `*=` | `x *= 5` | `x = x * 5` |
| `/=` | `x /= 5` | `x = x / 5` |
| `//=` | `x //= 5` | `x = x // 5` |
| `%=` | `x %= 5` | `x = x % 5` |
| `**=` | `x **= 2` | `x = x ** 2` |

### Example

```python
x = 10

x += 5
print(x)

x *= 2
print(x)

x -= 4
print(x)
```

### Output

```text
15
30
26
```

---

## 2.6 Membership Operators

Membership operators check whether a value exists in a sequence or collection.

Python provides:

- `in`
- `not in`

### Example

```python
fruits = ["apple", "banana", "orange"]

print("apple" in fruits)
print("grapes" not in fruits)
```

### Output

```text
True
True
```

### Practical Use

Membership operators are useful for checking whether an item exists in a list, tuple, set, string, or dictionary.

```python
username = "alex123"

if "alex" in username:
    print("Username contains alex")
```

Output:

```text
Username contains alex
```

**Important:** For dictionaries, membership checks keys by default, not values.

---

## 2.7 Identity Operators

Identity operators check whether two variables refer to the same object in memory.

Python provides:

- `is`
- `is not`

### Example

```python
a = [10, 20, 30]
b = a
c = [10, 20, 30]

print(a is b)
print(a is c)
print(a == c)
print(a is not c)
```

### Output

```text
True
False
True
True
```

### Difference between `==` and `is`

- `==` checks whether two objects have equal values.
- `is` checks whether two variables refer to the same object.

**Remember:** Use `is None` when checking whether a value is `None`.

```python
result = None

if result is None:
    print("No result available")
```

---

## 2.8 Bitwise Operators

Bitwise operators perform operations on the binary representation of integers.

| Operator | Name |
|---|---|
| `&` | AND |
| `|` | OR |
| `^` | XOR |
| `~` | NOT |
| `<<` | Left Shift |
| `>>` | Right Shift |

### Example

```python
a = 5
b = 3

print(a & b)
print(a | b)
print(a ^ b)
print(~a)
print(a << 1)
print(a >> 1)
```

### Output

```text
1
7
6
-6
10
2
```

### Binary Explanation

```text
5 = 0101
3 = 0011

AND = 0001 = 1
OR  = 0111 = 7
XOR = 0110 = 6
```

Bitwise operators are used in low-level programming, bit manipulation, permissions, and optimization tasks.

---

## 2.9 Operator Precedence

Operator precedence determines the order in which Python evaluates expressions.

### Example

```python
result = 10 + 5 * 2

print(result)
```

Output:

```text
20
```

Multiplication happens before addition.

### Common Precedence Order

From higher to lower precedence:

1. Parentheses `()`
2. Exponentiation `**`
3. Unary operators `+x`, `-x`, `~x`
4. Multiplication, division, floor division, modulus
5. Addition and subtraction
6. Bitwise operators
7. Comparisons, membership, and identity
8. `not`
9. `and`
10. `or`

Use parentheses to make complex expressions easier to understand.

```python
result = (10 + 5) * 2

print(result)
```

Output:

```text
30
```

---

## 2.10 Common Mistakes

1. Using `=` instead of `==` for comparison.
2. Assuming `/` returns an integer.
3. Confusing `is` with `==`.
4. Forgetting that `and` requires both conditions to be true.
5. Assuming floor division always rounds towards zero.
6. Forgetting that membership checks dictionary keys by default.

---

## 2.11 Practice Questions

1. Perform all seven arithmetic operations on two numbers.
2. Check whether a number is greater than 50.
3. Check whether a person is eligible if their age is at least 18 and they have an ID.
4. Use assignment operators to update a variable.
5. Check whether `"Python"` exists in a list of programming languages.
6. Demonstrate the difference between `is` and `==` using lists.
7. Perform AND, OR, XOR, and shift operations on two integers.
8. Predict the result of `10 + 5 * 2 ** 2`.


## Key Takeaways

- Arithmetic operators perform calculations.
- Comparison operators return Boolean results.
- Logical operators combine conditions.
- Assignment operators update variable values.
- Membership operators check whether an item exists in a collection.
- Identity operators check object identity.
- Bitwise operators work with binary representations.
- Operator precedence controls evaluation order.