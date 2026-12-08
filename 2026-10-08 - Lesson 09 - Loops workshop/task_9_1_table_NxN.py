# Lesson 9 - Task 9.1 (CORE) - Multiplication table
# Ask for a size N (2-9) and print the N × N table: a header row 1...N, then one row per
# number, with every cell right-aligned with width 3. Test with 3 and 9.

n = int(input("Size: "))

print("   ", end="")
for c in range(1, n + 1):
    print(f"{c:3}", end="")
print()

for r in range(1, n + 1):
    print(f"{r:3}", end="")
    for c in range(1, n + 1):
        print(f"{r * c:3}", end="")
    print()
