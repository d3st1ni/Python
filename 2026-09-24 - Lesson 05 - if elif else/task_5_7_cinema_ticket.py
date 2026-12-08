# Lesson 5 - Task 5.7 - Cinema ticket
# Ask for age, day type (weekday/weekend) and student (yes/no).
# Under 6: free. Weekend: 500. Weekday: 350, or 250 for students.
# Test: 5, weekend -> 0 · 20, weekend -> 500 · 20, weekday, student -> 250 · 30, weekday -> 350

age = int(input("Age: "))
day = input("Day type (weekday/weekend): ")
student = input("Student? (yes/no): ") == "yes"

if age < 6:
    price = 0                 # free beats every other rule
elif day == "weekend":
    price = 500
else:
    if student:
        price = 250
    else:
        price = 350

print(f"Price: {price}")
