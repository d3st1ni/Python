# Lesson 6 - Homework - Block B (intermediate, 3 tasks)

# ---------------------------------------------------------------
# Question 1: Taxi fare: distance and hour -> base 100 + 20/km, ×1.5 at night (22-5),
# minimum fare 150; negative distance is invalid.
distance = float(input("Distance, km: "))
hour = int(input("Hour (0-23): "))
if distance < 0:
    print("Invalid distance")
elif hour < 0 or hour > 23:
    print("Invalid hour")
else:
    fare = 100 + 20 * distance
    if hour >= 22 or hour <= 5:
        fare = fare * 1.5
    if fare < 150:
        fare = 150
    print(f"Fare: {fare:.2f}")

# ---------------------------------------------------------------
# Question 2: Speeding fine: speed and limit -> no fine, 500 (up to 20 over),
# 1500 (up to 40 over), 5000 + "licence suspended" above that.
speed = int(input("Speed: "))
limit = int(input("Limit: "))
over = speed - limit
if over <= 0:
    print("No fine")
elif over <= 20:
    print("Fine: 500")
elif over <= 40:
    print("Fine: 1500")
else:
    print("Fine: 5000, licence suspended")

# ---------------------------------------------------------------
# Question 3: Quadrant finder: x and y -> which quadrant the point is in, or which axis,
# or whether it is the origin.
x = float(input("x: "))
y = float(input("y: "))
if x == 0 and y == 0:
    print("Origin")
elif x == 0:
    print("On the Y axis")
elif y == 0:
    print("On the X axis")
elif x > 0 and y > 0:
    print("Quadrant I")
elif x < 0 and y > 0:
    print("Quadrant II")
elif x < 0:
    print("Quadrant III")
else:
    print("Quadrant IV")
