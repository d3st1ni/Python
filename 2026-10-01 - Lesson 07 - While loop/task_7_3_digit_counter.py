# Lesson 7 - Task 7.3 - Digit counter
# Ask for a positive whole number and print how many digits it has and the sum of its digits,
# using // and %, no strings.

n = int(input("Positive whole number: "))

count = 0
digit_sum = 0
while n > 0:
    digit_sum += n % 10     # last digit
    n //= 10                # remove it
    count += 1

print(f"Digits: {count}")
print(f"Sum of digits: {digit_sum}")
