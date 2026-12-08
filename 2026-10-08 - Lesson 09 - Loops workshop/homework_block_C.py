# Lesson 9 - Homework - Block C (the project, 1 task + bonus)

import random

# ---------------------------------------------------------------
# Question 1: "Lottery": the computer draws 3 DIFFERENT numbers from 1 to 10 (redraw with a
# while loop if a number repeats); the player enters 3 guesses; print the drawn numbers and
# how many they matched. (No lists yet: three variables.)
n1 = random.randint(1, 10)
n2 = random.randint(1, 10)
while n2 == n1:
    n2 = random.randint(1, 10)
n3 = random.randint(1, 10)
while n3 == n1 or n3 == n2:
    n3 = random.randint(1, 10)

matches = 0
for i in range(1, 4):
    guess = int(input(f"Guess {i}: "))
    if guess == n1 or guess == n2 or guess == n3:
        matches += 1
print(f"Drawn: {n1} {n2} {n3}")
print(f"Matches: {matches}")

# ---------------------------------------------------------------
# Question 2 (bonus): "Hangman-lite": a secret word; the player guesses letters and after each guess
# the word is printed with _ for unknown letters.
secret = "python"
guessed = ""                     # letters already guessed (a text accumulator)
while True:
    shown = ""
    hidden = 0
    for ch in secret:
        if ch in guessed:
            shown += ch
        else:
            shown += "_"
            hidden += 1
    print(shown)
    if hidden == 0:
        print("You got it!")
        break
    letter = input("Letter: ").lower()
    guessed += letter
