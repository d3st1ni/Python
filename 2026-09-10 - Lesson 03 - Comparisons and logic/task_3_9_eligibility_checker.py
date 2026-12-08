# Lesson 3 - Task 3.9 (Mini-project) - "Eligibility Checker"
# A club checks visitors at the door. Ask for: age, whether they have an ID (yes/no),
# whether they are a member (yes/no) and the money they carry. Print a report of four booleans:
#   can_enter     (18+ with ID)
#   free_entry    (member and under 25)
#   can_buy_drink (can_enter and money >= 10)
#   vip           (member and 30+ and money >= 100)
# No if/else: every line of the report is a boolean expression.

age = int(input("Age: "))
has_id = input("Has ID? (yes/no): ") == "yes"
member = input("Member? (yes/no): ") == "yes"
money = float(input("Money: "))

can_enter = age >= 18 and has_id
free_entry = member and age < 25
can_buy_drink = can_enter and money >= 10
vip = member and age >= 30 and money >= 100

print("=== Door report ===")
print(f"Can enter:     {can_enter}")
print(f"Free entry:    {free_entry}")
print(f"Can buy drink: {can_buy_drink}")
print(f"VIP:           {vip}")
print("===================")
