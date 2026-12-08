# Lesson 9 - Task 9.12 (STRETCH+)
# Add a "play again? (y/n)" loop around 9.10 and keep the best score (fewest attempts).
# Print it at the end: "Best: 4 tries in 3 games".

import random

best = 8          # worse than any win
games = 0
while True:
    games += 1
    secret = random.randint(1, 100)
    tries = 0
    guess = 0
    while tries < 7:
        guess = int(input("Your guess: "))
        if guess < 1 or guess > 100:
            print("1-100 only")
            continue
        tries += 1
        if guess == secret:
            print(f"Correct in {tries} tries!")
            if tries < best:
                best = tries
            break
        elif guess < secret:
            print("higher")
        else:
            print("lower")
    if guess != secret:
        print(f"You lost, it was {secret}")

    if input("Play again? (y/n) ") == "n":
        break

if best == 8:
    print(f"No wins in {games} games")
else:
    print(f"Best: {best} tries in {games} games")
