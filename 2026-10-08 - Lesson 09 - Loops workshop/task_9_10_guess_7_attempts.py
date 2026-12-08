# Lesson 9 - Task 9.10 (CORE) - Guess the number
# The computer picks 1-100. The player has 7 attempts. After each one: "higher" / "lower" /
# "correct". Out-of-range guesses do not count. After missing the 7th: "You lost, it was N".
# Count the attempts used.

import random

secret = random.randint(1, 100)
tries = 0
guess = 0
while tries < 7:
    guess = int(input("Your guess: "))
    if guess < 1 or guess > 100:
        print("1-100 only")
        continue                 # go back to the top without counting
    tries += 1
    if guess == secret:
        print(f"Correct in {tries} tries!")
        break
    elif guess < secret:
        print("higher")
    else:
        print("lower")

if guess != secret:
    print(f"You lost, it was {secret}")
