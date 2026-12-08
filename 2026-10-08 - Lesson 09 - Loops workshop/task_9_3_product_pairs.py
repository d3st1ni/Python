# Lesson 9 - Task 9.3 (STRETCH+)
# Ask for a number and print every pair from the 9 × 9 table whose product is that number,
# e.g. 12 -> 2×6, 3×4, 4×3, 6×2, or "not in the table".

target = int(input("Number: "))

found = 0
for a in range(1, 10):
    for b in range(1, 10):
        if a * b == target:
            print(f"{a}×{b}", end=" ")
            found += 1
if found == 0:
    print("not in the table")
else:
    print()
