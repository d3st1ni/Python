# Lesson 8 - Task 8.1
# Rewrite tasks 7.1 (multiplication table) and 7.4 (countdown by 2) from Lesson 7
# with for and range(). Then print all multiples of 7 from 7 to 70 on one line.

number = int(input("Number: "))
for i in range(1, 11):
    print(f"{number} × {i} = {number * i}")

start = int(input("Countdown start: "))
for n in range(start, 0, -2):
    print(n, end=" ")
print("Liftoff!")

for m in range(7, 71, 7):
    print(m, end=" ")
print()
