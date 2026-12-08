# Lesson 6 - Task 6.5 - Date checker
# Ask for day, month and year. Print "Valid date" or "Invalid date". Months 1-12; 30-day months are
# 4, 6, 9 and 11; February has 28 days, or 29 in a leap year.
# Test: 29 2 2024 -> valid · 29 2 2023 -> invalid · 31 4 2024 -> invalid · 31 12 2024 -> valid · 0 5 2024 -> invalid

day = int(input("Day: "))
month = int(input("Month: "))
year = int(input("Year: "))

if month < 1 or month > 12:
    print("Invalid date")
else:
    is_leap = (year % 4 == 0 and year % 100 != 0) or year % 400 == 0
    if month == 2:
        days_in_month = 29 if is_leap else 28
    elif month == 4 or month == 6 or month == 9 or month == 11:
        days_in_month = 30
    else:
        days_in_month = 31

    if 1 <= day <= days_in_month:
        print("Valid date")
    else:
        print("Invalid date")
