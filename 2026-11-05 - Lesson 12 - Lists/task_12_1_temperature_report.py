# Lesson 12 - Task 12.1 (CORE) - Temperature report
# With 18, 22, 20, 17, 25: print the first and last temperature, count the values strictly
# greater than 20 and compute the average with 1 decimal. Use a for loop to count and add.
# Check: 2 values above 20; average 20.4.

temps = [18, 22, 20, 17, 25]

above = 0
total = 0
for t in temps:
    total += t
    if t > 20:
        above += 1

print('First:', temps[0])
print('Last:', temps[-1])
print('Above 20:', above)
print(f'Average: {total / len(temps):.1f}')
