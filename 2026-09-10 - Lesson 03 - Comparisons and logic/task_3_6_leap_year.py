# Lesson 3 - Task 3.6
# Ask for a year and print whether it is a leap year. Rule: divisible by 4 and not by 100,
# or divisible by 400. Test with 2024, 1900, 2000.
# Expected: 2024 -> True, 1900 -> False, 2000 -> True

# Rule in plain English: (divisible by 4 AND NOT divisible by 100) OR divisible by 400
year = int(input("Year: "))

is_leap = (year % 4 == 0 and year % 100 != 0) or year % 400 == 0
print(f"{year} -> {is_leap}")
