# Lesson 5 - Homework - Block A (basic, 5 tasks)

# ---------------------------------------------------------------
# Question 1: Number -> "positive", "negative" or "zero".
n = float(input("Number: "))
if n > 0:
    print("positive")
elif n < 0:
    print("negative")
else:
    print("zero")

# ---------------------------------------------------------------
# Question 2: Temperature advice: below 0 "coat", 0-15 "jacket", 16-25 "t-shirt",
# above 25 "stay in the shade".
t = float(input("Temperature: "))
if t < 0:
    print("coat")
elif t < 16:
    print("jacket")
elif t <= 25:
    print("t-shirt")
else:
    print("stay in the shade")

# ---------------------------------------------------------------
# Question 3: Day number 1-7 -> day name; anything else -> "Invalid day".
day = int(input("Day number: "))
if day == 1:
    print("Monday")
elif day == 2:
    print("Tuesday")
elif day == 3:
    print("Wednesday")
elif day == 4:
    print("Thursday")
elif day == 5:
    print("Friday")
elif day == 6:
    print("Saturday")
elif day == 7:
    print("Sunday")
else:
    print("Invalid day")

# ---------------------------------------------------------------
# Question 4: Two words -> which is longer, or "same length".
w1 = input("First word: ")
w2 = input("Second word: ")
if len(w1) > len(w2):
    print(w1)
elif len(w2) > len(w1):
    print(w2)
else:
    print("same length")

# ---------------------------------------------------------------
# Question 5: Rewrite three if/else blocks from class as ternaries.
x = int(input("Whole number: "))
parity = "even" if x % 2 == 0 else "odd"                  # Task 5.1
age = int(input("Age: "))
status = "adult" if age >= 18 else "minor"                 # theory example
door = "Welcome!" if age >= 18 else "Sorry, 18+ only"      # Task 5.5 simplified
print(parity, status, door)
