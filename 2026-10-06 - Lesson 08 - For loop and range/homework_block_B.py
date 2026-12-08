# Lesson 8 - Homework - Block B (intermediate, 3 tasks)

# ---------------------------------------------------------------
# Question 1: Prime test: for n >= 2, loop d from 2 to n - 1 and stop (break) at the first
# divisor; print prime / not prime and the divisor found.
n = int(input("n (>= 2): "))
divisor = 0
for d in range(2, n):
    if n % d == 0:
        divisor = d
        break
if divisor == 0:
    print(f"{n} is prime")
else:
    print(f"{n} is not prime, divisor: {divisor}")

# ---------------------------------------------------------------
# Question 2: Palindrome: walk a word from both ends with a loop over
# range(len(w) // 2) and say whether it reads the same backwards.
w = input("Word: ")
is_palindrome = True
for i in range(len(w) // 2):
    if w[i] != w[len(w) - 1 - i]:
        is_palindrome = False
        break
print("palindrome" if is_palindrome else "not a palindrome")

# ---------------------------------------------------------------
# Question 3: Run summary: for "aaabccdddd" print "a3 b1 c2 d4": keep the current
# character and a run counter, and flush when the character changes.
text = input("Text (e.g. aaabccdddd): ")
if len(text) > 0:
    current = text[0]
    run = 0
    result = ""
    for ch in text:
        if ch == current:
            run += 1
        else:
            result += current + str(run) + " "
            current = ch
            run = 1
    result += current + str(run)      # flush the last run
    print(result)
