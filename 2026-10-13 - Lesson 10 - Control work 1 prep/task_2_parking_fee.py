# Lesson 10 - Control Work 1 Prep - Part B - Task 2 (2 points): rules -> validate first -> if/elif/else
# Example: parking fee. Ask for hours and whether the driver is a resident. Hours <= 0 is invalid.
# The first hour is free; hours 2-3 cost 100 each; every hour after the 3rd costs 150.
# Residents pay half. Example: 5 hours, resident -> Fee: 250

h = int(input("Hours: "))
resident = input("Resident? ") == "yes"

if h <= 0:
    print("Invalid hours")
else:
    if h <= 1:
        fee = 0
    elif h <= 3:
        fee = (h - 1) * 100
    else:
        fee = 200 + (h - 3) * 150
    if resident:                 # the modifier goes in a SEPARATE if, after the ladder
        fee = fee / 2
    print(f"Fee: {fee:g}")       # :g removes the extra .0
