# Lesson 7 - Task 7.4 - Countdown
# Ask for a start value and print down to 1, then "Liftoff!". Then change it to count down by 2
# and see what happens with an odd start.
# The condition must be > 0, not == 0 (with == 0 and starting at 5 the loop never even starts).

start = int(input("Start: "))

n = start
while n > 0:
    print(n)
    n -= 1
print("Liftoff!")

# By 2: with an odd start (e.g. 5) it prints 5 3 1 and skips 0,
# that is why the condition must be > 0 and not != 0 (otherwise it would be an infinite loop).
n = start
while n > 0:
    print(n)
    n -= 2
print("Liftoff!")
