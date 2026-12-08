# Lesson 5 - Task 5.4 - Leap year v2
# Reuse your Lesson 3 expression, but now print a sentence:
# "2024 is a leap year" or "1900 is not a leap year".

year = int(input("Year: "))

is_leap = (year % 4 == 0 and year % 100 != 0) or year % 400 == 0

if is_leap:
    print(f"{year} is a leap year")
else:
    print(f"{year} is not a leap year")
