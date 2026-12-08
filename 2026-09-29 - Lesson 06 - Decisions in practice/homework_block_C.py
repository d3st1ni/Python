# Lesson 6 - Homework - Block C (1 mandatory + 1 bonus)

# ---------------------------------------------------------------
# Question 1 (mandatory): "Ticket Office": age, day (weekday/weekend), hour and student
# -> price with at least 6 different outcomes and full validation of every input.
age = int(input("Age: "))
day = input("Day (weekday/weekend): ")
hour = int(input("Hour (0-23): "))
student = input("Student? (yes/no): ")

valid = True
if age < 0 or age > 120:
    print("Invalid age")
    valid = False
elif day != "weekday" and day != "weekend":
    print("Invalid day")
    valid = False
elif hour < 0 or hour > 23:
    print("Invalid hour")
    valid = False
elif student != "yes" and student != "no":
    print("Invalid student answer")
    valid = False

if valid:
    if age < 6:
        price = 0                        # 1) young children free
    elif age >= 65:
        price = 200                      # 2) seniors
    elif day == "weekend":
        price = 600 if hour >= 18 else 500   # 3) and 4) weekend night / day
    elif student == "yes":
        price = 250                      # 5) student on a weekday
    elif hour < 12:
        price = 300                      # 6) weekday morning session
    else:
        price = 400                      # 7) normal weekday
    print(f"Price: {price}")

# ---------------------------------------------------------------
# Question 2 (bonus): "Perfect date": extend Task 6.5 to also print the day of the year
# (1-366) using the days of all previous months.
d = int(input("Day: "))
m = int(input("Month: "))
y = int(input("Year: "))

if m < 1 or m > 12:
    print("Invalid date")
else:
    leap = (y % 4 == 0 and y % 100 != 0) or y % 400 == 0
    feb = 29 if leap else 28
    if m == 2:
        dim = feb
    elif m == 4 or m == 6 or m == 9 or m == 11:
        dim = 30
    else:
        dim = 31

    if not 1 <= d <= dim:
        print("Invalid date")
    else:
        # accumulated days of the previous months (no loops yet: an elif ladder)
        if m == 1:
            before = 0
        elif m == 2:
            before = 31
        elif m == 3:
            before = 31 + feb
        elif m == 4:
            before = 31 + feb + 31
        elif m == 5:
            before = 31 + feb + 31 + 30
        elif m == 6:
            before = 31 + feb + 31 + 30 + 31
        elif m == 7:
            before = 31 + feb + 31 + 30 + 31 + 30
        elif m == 8:
            before = 31 + feb + 31 + 30 + 31 + 30 + 31
        elif m == 9:
            before = 31 + feb + 31 + 30 + 31 + 30 + 31 + 31
        elif m == 10:
            before = 31 + feb + 31 + 30 + 31 + 30 + 31 + 31 + 30
        elif m == 11:
            before = 31 + feb + 31 + 30 + 31 + 30 + 31 + 31 + 30 + 31
        else:
            before = 31 + feb + 31 + 30 + 31 + 30 + 31 + 31 + 30 + 31 + 30
        print(f"Valid date, day {before + d} of the year")
