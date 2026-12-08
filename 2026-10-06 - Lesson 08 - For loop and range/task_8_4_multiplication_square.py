# Lesson 8 - Task 8.4
# Multiplication square 1-9: nine rows, nine columns, numbers aligned with width 3.
# Add a header row 1...9 on top.

print("   ", end="")
for col in range(1, 10):          # header
    print(f"{col:3}", end="")
print()

for row in range(1, 10):
    print(f"{row:3}", end="")
    for col in range(1, 10):
        print(f"{row * col:3}", end="")
    print()
