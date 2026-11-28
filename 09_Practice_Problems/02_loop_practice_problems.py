# 2. Loop Practice Problems


# Problem 1: Print Numbers from 1 to 10

i = 1

while i <= 10:
    print(i)
    i += 1


# Problem 2: Print Even Numbers from 2 to 10

i = 2

while i <= 10:
    print(i)
    i += 2


# Problem 3: Stop a Loop Using break

i = 1

while i <= 10:
    if i == 6:
        break

    print(i)
    i += 1


# Problem 4: Skip an Iteration Using continue

i = 0

while i < 10:
    i += 1

    if i == 5:
        continue

    print(i)


# Problem 5: Input Until Zero

while True:
    number = int(input("Enter a number (0 to stop): "))

    if number == 0:
        print("Loop stopped.")
        break

    print("You entered:", number)


# Problem 6: Star Pattern Using Nested While Loops

rows = 5
i = 1

while i <= rows:
    j = 1

    while j <= i:
        print("*", end=" ")

        j += 1

    print()
    i += 1