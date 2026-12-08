# Lesson 5 - Task 5.6 - Ternary drills
# Ask for a number n and print with one ternary each: "positive" / "not positive",
# its absolute value, and "1 file" vs "n files" with the right plural.

n = int(input("n: "))

print("positive" if n > 0 else "not positive")
print(n if n >= 0 else -n)
print(f"{n} file{'s' if n != 1 else ''}")
