# Lesson 5 - Homework - Block C (1 mandatory + 1 bonus)

# ---------------------------------------------------------------
# Question 1 (mandatory): "Door report v3": the Eligibility Checker with a message for every
# combination of age, ID, membership and money; at least 5 different outcomes.
age = int(input("Age: "))
has_id = input("Has ID? (yes/no): ") == "yes"
member = input("Member? (yes/no): ") == "yes"
money = float(input("Money: "))

if age < 18:
    print("Sorry, 18+ only")
elif not has_id:
    print("Show your ID, please")
elif member and age >= 30 and money >= 100:
    print("Welcome to the VIP area!")
elif member and age < 25:
    print("Welcome! Free entry for young members")
elif money >= 10:
    print("Welcome! You can buy a drink")
else:
    print("Welcome! (not enough money for a drink)")

# ---------------------------------------------------------------
# Question 2 (bonus): Rock-Paper-Scissors for two players who type their moves;
# print the winner or "Draw", and handle invalid moves.
p1 = input("Player 1 (rock/paper/scissors): ")
p2 = input("Player 2 (rock/paper/scissors): ")

valid1 = p1 == "rock" or p1 == "paper" or p1 == "scissors"
valid2 = p2 == "rock" or p2 == "paper" or p2 == "scissors"

if not valid1 or not valid2:
    print("Invalid move")
elif p1 == p2:
    print("Draw")
elif (p1 == "rock" and p2 == "scissors") or (p1 == "scissors" and p2 == "paper") or (p1 == "paper" and p2 == "rock"):
    print("Player 1 wins")
else:
    print("Player 2 wins")
