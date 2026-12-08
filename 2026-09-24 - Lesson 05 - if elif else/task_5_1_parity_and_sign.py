# Lesson 5 - Task 5.1
# Ask for a whole number. Print whether it is even or odd, and on a second line
# whether it is positive, negative or zero.

n = int(input("Number: "))

if n % 2 == 0:
    print(f"{n} is even")
else:
    print(f"{n} is odd")

if n > 0:
    print(f"{n} is positive")
elif n < 0:
    print(f"{n} is negative")
else:
    print(f"{n} is zero")
