# Lesson 10 - Control Work 1 Prep - Part A (similar example, not the exam one)
# Six code snippets: write the EXACT output (spaces, .0, number of lines).

print(10 // 3, 10 % 3)          # 3 1
for i in range(1, 7, 2):
    print(i, end=' ')           # 1 3 5   (with a trailing space)
print()

# More examples of each type of question:
# Q1 operators
print(17 / 4, 17 // 4, 17 % 4)          # 4.25 4 1
# Q2 formatting
print(f"{12345.678:,.1f}")              # 12,345.7
# Q3 casting and truthiness
print(int("7") + 1, bool("0"))          # 8 True
# Q4 if / elif / else chain
x = 75
if x >= 90:
    print("A")
elif x >= 70:
    print("B")                          # this branch wins
else:
    print("C")
# Q5 while loop (trace: one row per round)
n = 1
while n < 20:
    n *= 3
print(n)                                # 27
# Q6 nested for: the inner loop runs fully for every round of the outer one
for r in range(3):
    for c in range(r + 1):
        print(c, end='')
    print()                             # 0 / 01 / 012
