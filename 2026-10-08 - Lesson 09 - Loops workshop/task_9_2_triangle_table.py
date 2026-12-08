# Lesson 9 - Task 9.2 (STRETCH) - Lower-triangle version
# Print only the cells where column <= row (each product once: 2×3 but not 3×2).
# Keep the alignment.

n = int(input("Size: "))

print("   ", end="")
for c in range(1, n + 1):
    print(f"{c:3}", end="")
print()

for r in range(1, n + 1):
    print(f"{r:3}", end="")
    for c in range(1, r + 1):          # the inner range depends on the row
        print(f"{r * c:3}", end="")
    print()
