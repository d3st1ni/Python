# Lesson 3 - Task 3.2
# Ask for an age. Print "Adult: True/False" (18 or older) and "Teenager: True/False" (13 to 19 inclusive).
# Example: How old are you? 16  ->  Adult: False   Teenager: True

age = int(input("How old are you? "))

print(f"Adult: {age >= 18}")
print(f"Teenager: {13 <= age <= 19}")     # chained comparison
