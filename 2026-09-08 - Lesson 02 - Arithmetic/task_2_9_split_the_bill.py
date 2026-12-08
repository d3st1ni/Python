# Lesson 2 - Task 2.9 (Mini-project) - "Split the Bill"
# Ask for the bill amount, the tip percentage and the number of people.
# Print the tip, the grand total and how much each person pays, rounded UP to whole
# units so the group never comes up short. Also show how much change is left over.
# Example: 2380, 10 %, 3 people -> Tip 238.00, Total 2,618.00, Each pays 873, Change 1.00

import math

bill = float(input("Bill amount: "))
tip_percent = float(input("Tip (%): "))
people = int(input("Number of people: "))

tip = bill * tip_percent / 100
total = bill + tip
per_person = math.ceil(total / people)
change = per_person * people - total

print("=== Split the Bill ===")
print(f"Tip:       {tip:10,.2f}")
print(f"Total:     {total:10,.2f}")
print(f"Each pays: {per_person:7}")
print(f"Change:    {change:10,.2f}")
print("======================")
