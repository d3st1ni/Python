# Lesson 8 - Task 8.2
# Sum of every third number from 3 to 300 and, separately, the sum of the odd numbers below 100.
# Print both. (3 + 6 + ... + 300 has 100 terms.)

total_threes = 0
for n in range(3, 301, 3):
    total_threes += n

total_odds = 0
for n in range(1, 100, 2):
    total_odds += n

print(f"Sum of every third number 3..300: {total_threes}")   # 15150
print(f"Sum of odd numbers below 100: {total_odds}")         # 2500
