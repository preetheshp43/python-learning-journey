# 1. Match-Case in Python

## 1. What is Match-Case?

`match-case` is a control-flow statement introduced in Python 3.10.

It compares a value against different patterns and executes the matching case.

It is similar to the switch statement found in other programming languages, but Python's pattern matching is more powerful.

### Syntax

```python
match variable:
    case value1:
        # Code
    case value2:
        # Code
    case _:
        # Default case
```

## 2. Basic Example

```python
day = 2

match day:
    case 1:
        print("Monday")
    case 2:
        print("Tuesday")
    case 3:
        print("Wednesday")
    case _:
        print("Invalid day")
```

Output:
```text
Tuesday
```

## 3. Default Case (`_`)

The underscore `_` acts as a wildcard pattern.

It matches anything that hasn't matched an earlier case.

```python
choice = 5

match choice:
    case 1:
        print("Start")
    case 2:
        print("Settings")
    case _:
        print("Invalid choice")
```

## 4. Multiple Values in One Case (`|`)

The `|` operator allows multiple patterns in a single case.

```python
day = "Saturday"

match day:
    case "Saturday" | "Sunday":
        print("Weekend")
    case "Monday" | "Tuesday" | "Wednesday" | "Thursday" | "Friday":
        print("Weekday")
    case _:
        print("Invalid day")
```

## 5. Guards in Match-Case

A guard is an additional condition written using `if` inside a case.

```python
number = 15

match number:
    case n if n > 0:
        print("Positive number")
    case n if n < 0:
        print("Negative number")
    case _:
        print("Zero")
```

## 6. Structural Pattern Matching

Match-case can also match the structure of lists and tuples.

```python
point = (10, 20)

match point:
    case (0, 0):
        print("Origin")
    case (x, 0):
        print("X-axis:", x)
    case (0, y):
        print("Y-axis:", y)
    case (x, y):
        print("Point:", x, y)
```

## 7. Important Difference: Literal vs Variable Capture

Be careful when using variable names in patterns.

```python
status = "success"

match status:
    case "success":
        print("Operation completed")
    case "error":
        print("Something went wrong")
```

Here, `"success"` and `"error"` are literal patterns.

However:

```python
match status:
    case result:
        print(result)
```

`result` captures the matched value. It does not compare the value against an existing variable named `result`.

## 8. Match-Case vs If-Elif

| Match-Case | If-Elif |
|---|---|
| Matches patterns | Checks Boolean conditions |
| Supports structural matching | Uses logical conditions |
| Uses `case` | Uses `elif` |
| Supports wildcard `_` | Uses `else` as default |

## 9. Common Mistakes

1. Using match-case in Python versions below 3.10.
2. Forgetting the underscore default case when one is needed.
3. Confusing variable capture with literal matching.
4. Writing cases in the wrong order when an earlier pattern already matches.

## 10. Practice Questions

1. What is match-case?
2. What is the purpose of `_`?
3. How do you match multiple values in one case?
4. What is a guard?
5. What is structural pattern matching?
6. What is the difference between a literal pattern and a capture pattern?

## 11. Coding Practice

1. Create a calculator using match-case.
2. Check whether a day is a weekday or weekend.
3. Categorize a number as positive, negative, or zero using guards.
4. Match a tuple representing a coordinate point.