# Lesson 1 - Task 1.6
# Ask for a name and an age (number) and print:
# "Ivan, you are 20 years old. In 10 years, you will be 30 years old."

name = input("Enter your name: ")
age = int(input("How old are you? "))    # input() always returns str -> int()

print(f"{name}, you are {age} years old. In 10 years, you will be {age + 10} years old.")
