# 1. Match-Case in Python

# 1. Basic Match-Case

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


# 2. Default Case

choice = 5

match choice:
    case 1:
        print("Start")
    case 2:
        print("Settings")
    case _:
        print("Invalid choice")


# 3. Multiple Values Using |

day = "Saturday"

match day:
    case "Saturday" | "Sunday":
        print("Weekend")
    case "Monday" | "Tuesday" | "Wednesday" | "Thursday" | "Friday":
        print("Weekday")
    case _:
        print("Invalid day")


# 4. Guards

number = 15

match number:
    case n if n > 0:
        print("Positive number")
    case n if n < 0:
        print("Negative number")
    case _:
        print("Zero")


# 5. Structural Pattern Matching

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


# 6. Calculator Using Match-Case

num1 = 20
num2 = 10
operator = "+"

match operator:
    case "+":
        print("Result:", num1 + num2)
    case "-":
        print("Result:", num1 - num2)
    case "*":
        print("Result:", num1 * num2)
    case "/":
        if num2 != 0:
            print("Result:", num1 / num2)
        else:
            print("Cannot divide by zero")
    case _:
        print("Invalid operator")