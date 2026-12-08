# Lesson 7 - Homework - Block C (1 mandatory + 1 bonus)

# ---------------------------------------------------------------
# Question 1 (mandatory): "Vending machine": items with prices in if/elif, a loop to insert
# coins that accepts only 1/2/5/10, gives the product when there is enough money, returns the
# change and repeats until "exit".
while True:
    print("Items: 1 - water (25) | 2 - chips (40) | 3 - chocolate (55) | exit")
    choice = input("Choose: ")
    if choice == "exit":
        print("Bye")
        break
    if choice == "1":
        name = "water"
        price = 25
    elif choice == "2":
        name = "chips"
        price = 40
    elif choice == "3":
        name = "chocolate"
        price = 55
    else:
        print("Unknown item")
        continue

    inserted = 0
    while inserted < price:
        coin = int(input(f"Insert coin ({inserted}/{price}): "))
        if coin == 1 or coin == 2 or coin == 5 or coin == 10:
            inserted += coin
        else:
            print("Only 1, 2, 5 or 10")
    print(f"Here is your {name}. Change: {inserted - price}")

# ---------------------------------------------------------------
# Question 2 (bonus): "Loop bug hunt": write 4 loops, each with one of the four infinite-loop
# bugs, with a comment explaining the fix.
# (They are commented out so the file does not hang when you run it.)

# Bug 1: forgetting the step -> n never changes
# n = 1
# while n <= 5:
#     print(n)
# Fix: add n += 1 inside the loop.

# Bug 2: step in the wrong direction -> n goes down and is always <= 5
# n = 1
# while n <= 5:
#     n -= 1
# Fix: n += 1 (count up if the condition is <).

# Bug 3: a condition that never becomes False -> 0, 3, 6, 9, 12... skips 10
# n = 0
# while n != 10:
#     n += 3
# Fix: use while n < 10.

# Bug 4: step after a continue -> with an even n the += 1 is never reached
# n = 0
# while n < 10:
#     if n % 2 == 0:
#         continue
#     n += 1
# Fix: put n += 1 at the start of the body, before the continue.
