# Lesson 9 - Task 9.11 (STRETCH) - The reverse game
# YOU think of a number 1-100 and the computer guesses. It asks "Is it 50? (h/l/y)", you answer, it narrows
# the range and tries the middle again. Count its attempts: never more than 7.
# Example: Is it 50? l -> Is it 25? h -> Is it 37? h -> Is it 43? y -> "Got it in 4 tries"

low = 1
high = 100
tries = 0
while True:
    if low > high:
        print("You cheated!")
        break
    guess = (low + high) // 2
    tries += 1
    answer = input(f"Is it {guess}? (h/l/y) ")
    if answer == "y":
        print(f"Got it in {tries} tries")
        break
    elif answer == "h":
        low = guess + 1
    elif answer == "l":
        high = guess - 1
    else:
        print("Answer h, l or y")
        tries -= 1           # a mistyped answer does not count as an attempt
