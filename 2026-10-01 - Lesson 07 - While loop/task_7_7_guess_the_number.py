# Lesson 7 - Task 7.7 - Guess the number
# The computer picks 1-100 (secret = random.randint(1, 100)). Ask for guesses until correct;
# say "higher" or "lower". Count the attempts and reject guesses outside 1-100 without counting them.

import random

secret = random.randint(1, 100)
tries = 0

while True:
    guess = int(input("Your guess: "))
    if guess < 1 or guess > 100:
        print("1-100 only")
        continue                  # go back to the top BEFORE counting
    tries += 1
    if guess == secret:
        print(f"Correct! {tries} tries")
        break
    elif guess < secret:
        print("higher")
    else:
        print("lower")
