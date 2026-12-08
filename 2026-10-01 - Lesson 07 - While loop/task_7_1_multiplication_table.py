# Lesson 7 - Task 7.1 - Multiplication table
# Ask for a number and print its table from ×1 to ×10, one line each: "7 × 3 = 21".

number = int(input("Number: "))

i = 1                       # start
while i <= 10:              # condition
    print(f"{number} × {i} = {number * i}")
    i += 1                  # step
