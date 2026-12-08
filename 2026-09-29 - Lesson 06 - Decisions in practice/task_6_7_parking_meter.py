# Lesson 6 - Task 6.7 (Mini-project) - "Parking Meter"
# Ask for the arrival hour, the leaving hour (both 0-23, same day) and whether the driver has a
# resident card (yes/no). Rules: the first hour is free · then 100 per hour up to 4 hours · every hour
# after the 4th costs 150 · residents pay half · leaving before arriving, or an hour
# outside 0-23, is invalid. Print the paid hours and the total.
# Examples: 9->10 no -> 0 / 0 · 9->12 no -> 2 / 200 · 8->15 yes -> 6 / 375 · 15->9 -> Invalid

arrive = int(input("Arrival hour: "))
leave = int(input("Departure hour: "))
resident = input("Resident card? (yes/no): ") == "yes"

valid = True
if arrive < 0 or arrive > 23 or leave < 0 or leave > 23:
    print("Invalid: hours must be 0-23")
    valid = False
elif leave < arrive:
    print("Invalid: departure before arrival")
    valid = False

if valid:
    hours = leave - arrive
    if hours <= 1:
        paid_hours = 0
        total = 0
    elif hours <= 4:
        paid_hours = hours - 1
        total = paid_hours * 100
    else:
        paid_hours = hours - 1
        total = 3 * 100 + (hours - 4) * 150
    total = total // 2 if resident else total     # resident discount, once, at the end
    print(f"Paid hours: {paid_hours}   Total: {total}")
