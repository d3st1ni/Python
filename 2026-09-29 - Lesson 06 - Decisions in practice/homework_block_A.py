# Lesson 6 - Homework - Block A (basic, 5 tasks)

# ---------------------------------------------------------------
# Question 1: Age category: child (<12), teen (12-17), adult (18-64), senior (65+);
# negative age is invalid.
age = int(input("Age: "))
if age < 0:
    print("Invalid age")
elif age < 12:
    print("child")
elif age < 18:
    print("teen")
elif age < 65:
    print("adult")
else:
    print("senior")

# ---------------------------------------------------------------
# Question 2: Water state at a temperature: ice / liquid / steam, with the two boundary
# values decided and commented.
t = float(input("Temperature, °C: "))
if t <= 0:            # decision: at exactly 0 °C we call it ice
    print("ice")
elif t < 100:         # decision: at exactly 100 °C it is already steam
    print("liquid")
else:
    print("steam")

# ---------------------------------------------------------------
# Question 3: Exam result: score 0-100 -> fail (<50), pass, merit (70+), distinction (85+);
# reject values outside 0-100.
score = int(input("Score: "))
if score < 0 or score > 100:
    print("Invalid score")
elif score >= 85:
    print("distinction")
elif score >= 70:
    print("merit")
elif score >= 50:
    print("pass")
else:
    print("fail")

# ---------------------------------------------------------------
# Question 4: Coin change: an amount in rubles -> how many 100, 50 and 10 notes/coins
# (// and %); invalid if negative.
amount = int(input("Amount in rubles: "))
if amount < 0:
    print("Invalid amount")
else:
    n100 = amount // 100
    rest = amount % 100
    n50 = rest // 50
    rest = rest % 50
    n10 = rest // 10
    rest = rest % 10
    print(f"100: {n100}  50: {n50}  10: {n10}  (left: {rest})")

# ---------------------------------------------------------------
# Question 5: Season by month number, "Invalid month" otherwise.
month = int(input("Month: "))
if month < 1 or month > 12:
    print("Invalid month")
elif month == 12 or month <= 2:
    print("winter")
elif month <= 5:
    print("spring")
elif month <= 8:
    print("summer")
else:
    print("autumn")
