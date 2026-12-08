# Lesson 3 - Task 3.4
# Ask for two words. Print whether they are identical, whether the first comes earlier alphabetically,
# and whether the first is longer. Try "Zoe" and "adam" and explain the result.

first = input("First word: ")
second = input("Second word: ")

print(f"Identical: {first == second}")
print(f"First comes earlier: {first < second}")
print(f"First is longer: {len(first) > len(second)}")

# "Zoe" < "adam" is True because Python compares character codes:
# all CAPITALS (A-Z) come before all lowercase letters (a-z), and 'Z' < 'a'.
