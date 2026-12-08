# Lesson 3 - Homework - Block B (intermediate, 3 tasks)

# ---------------------------------------------------------------
# Question 1: Password check: ask for a password and print whether it is 8+ characters
# and not equal to "password".
password = input("Password: ")
print(f"Good password: {len(password) >= 8 and password != 'password'}")

# ---------------------------------------------------------------
# Question 2: Triangle test: three side lengths -> print whether they can form a triangle
# (each side < sum of the other two).
a = float(input("Side a: "))
b = float(input("Side b: "))
c = float(input("Side c: "))
print(f"Triangle: {a < b + c and b < a + c and c < a + b}")

# ---------------------------------------------------------------
# Question 3: Weekend planner: temperature and rain (yes/no) -> print
# good_for_picnic (20-30 °C and no rain) and good_for_cinema (not good_for_picnic).
temperature = float(input("Temperature: "))
rain = input("Rain? (yes/no): ") == "yes"
good_for_picnic = 20 <= temperature <= 30 and not rain
good_for_cinema = not good_for_picnic
print(f"Good for picnic: {good_for_picnic}")
print(f"Good for cinema: {good_for_cinema}")
