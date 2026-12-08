# Lesson 5 - Task 5.8 - Triangle classifier
# Ask for three side lengths. Print "Not a triangle", "Equilateral", "Isosceles" or "Scalene".
# Test: 3 3 3 · 3 3 5 · 3 4 5 · 1 2 10

a = float(input("a: "))
b = float(input("b: "))
c = float(input("c: "))

if not (a < b + c and b < a + c and c < a + b):
    print("Not a triangle")
elif a == b == c:
    print("Equilateral")
elif a == b or b == c or a == c:
    print("Isosceles")
else:
    print("Scalene")
