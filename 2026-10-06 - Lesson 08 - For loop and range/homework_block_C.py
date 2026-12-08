# Lesson 8 - Homework - Block C (1 mandatory + 1 bonus)

import random

# ---------------------------------------------------------------
# Question 1 (mandatory): "Multiplication quiz": 10 rounds with for; each round picks two numbers with
# random.randint, asks for the product and counts correct answers; at the end prints the score
# and a bar of stars.
correct = 0
for round_number in range(1, 11):
    a = random.randint(2, 9)
    b = random.randint(2, 9)
    answer = int(input(f"Round {round_number}: {a} × {b} = "))
    if answer == a * b:
        correct += 1
        print("Right!")
    else:
        print(f"No, it was {a * b}")
print(f"Score: {correct}/10")
print("*" * correct)

# ---------------------------------------------------------------
# Question 2 (bonus): Rewrite the ATM menu loop (Lesson 7): which parts must stay
# while and which could be for? One sentence per loop explaining the choice.
#
# - PIN loop: could be for attempt in range(3), because we know the MAXIMUM number of rounds (3)
#   and we leave early with break if the PIN is correct.
# - Menu loop: must stay while True, because we do not know how many operations the user
#   will do; it only ends when they choose 0.
# - (Withdrawal checks: they are not loops, they are if + continue inside the menu while.)

for attempt in range(3):              # for version of the PIN loop
    pin = int(input("PIN: "))
    if pin == 1234:
        print("Welcome!")
        break
    print("Wrong PIN")
