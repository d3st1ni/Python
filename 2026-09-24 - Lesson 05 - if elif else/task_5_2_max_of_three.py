# Lesson 5 - Task 5.2
# Ask for three numbers and print the largest one, without using max().

a = float(input("First: "))
b = float(input("Second: "))
c = float(input("Third: "))

if a > b:
    largest = a
else:
    largest = b

if c > largest:
    largest = c

print(f"Largest: {largest}")
