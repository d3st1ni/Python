# Lesson 7 - Task 7.5 - Stubborn input
# Ask for an age until the user types a number from 0 to 120. On a bad value print
# "Try again" and ask again. After at most 3 failed attempts, print "Giving up" and stop.
# Example: 200 -> Try again · -5 -> Try again · 300 -> Giving up

attempts = 0
while True:
    age = int(input("Age: "))
    if 0 <= age <= 120:
        print(f"Thanks! Age: {age}")
        break
    attempts += 1
    if attempts == 3:
        print("Giving up")
        break
    print("Try again")
