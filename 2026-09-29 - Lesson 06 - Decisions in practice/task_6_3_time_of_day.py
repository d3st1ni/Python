# Lesson 6 - Task 6.3 - Time of day
# Ask for an hour 0-23 and print: night (22-5), morning (6-11), afternoon (12-17), evening (18-21).
# Anything else: "Invalid hour".

hour = int(input("Hour (0-23): "))

if hour < 0 or hour > 23:
    print("Invalid hour")
elif hour >= 22 or hour <= 5:          # night wraps around midnight
    print("night")
elif hour <= 11:
    print("morning")
elif hour <= 17:
    print("afternoon")
else:
    print("evening")
