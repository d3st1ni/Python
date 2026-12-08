# Lesson 2 - Task 2.5
# A two-digit number n = 47. Print the sum of its digits (4 + 7 = 11) and the number
# with its digits reversed (74), using arithmetic only, no strings.

n = 47

tens = n // 10        # 4
ones = n % 10         # 7
digit_sum = tens + ones
reversed_n = ones * 10 + tens

print(f"Sum of digits: {digit_sum}")
print(f"Reversed: {reversed_n}")
