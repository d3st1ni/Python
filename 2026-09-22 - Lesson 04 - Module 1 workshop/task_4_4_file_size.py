# Lesson 4 - Task 4.4 - File size converter
# Ask for a size in bytes and print it in KB, MB and GB (base 1024) with 2 decimals. Then show
# how the same disk is advertised in "decimal" GB (base 1000).
# Try 500_000_000_000: a "500 GB" disk.

size = int(input("Size in bytes: "))

print(f"KB: {size / 1024:,.2f}")
print(f"MB: {size / 1024 ** 2:,.2f}")
print(f"GB: {size / 1024 ** 3:,.2f}")
print(f"Advertised GB (base 1000): {size / 1000 ** 3:,.2f}")
