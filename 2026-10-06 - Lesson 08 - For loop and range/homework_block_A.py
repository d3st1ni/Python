# Lesson 8 - Homework - Block A (basic, 5 tasks)

# ---------------------------------------------------------------
# Question 1: Print 1 to 20, but multiples of 3 as "Fizz" (an if inside a for).
for i in range(1, 21):
    if i % 3 == 0:
        print("Fizz", end=" ")
    else:
        print(i, end=" ")
print()

# ---------------------------------------------------------------
# Question 2: Sum of squares 1² + 2² + ... + n² for an n from input; compare it with n(n+1)(2n+1)/6.
n = int(input("n: "))
total = 0
for i in range(1, n + 1):
    total += i * i
formula = n * (n + 1) * (2 * n + 1) // 6
print(f"Loop: {total}  Formula: {formula}  Same: {total == formula}")

# ---------------------------------------------------------------
# Question 3: Reverse a word with a loop that goes from the last index down to 0:
# range(len(w) - 1, -1, -1)
w = input("Word to reverse: ")
reversed_w = ""
for i in range(len(w) - 1, -1, -1):
    reversed_w += w[i]
print(reversed_w)

# ---------------------------------------------------------------
# Question 4: Count how many times a chosen letter appears in a sentence (case-insensitive).
sentence = input("Sentence: ")
letter = input("Letter: ").lower()
count = 0
for ch in sentence.lower():
    if ch == letter:
        count += 1
print(f"'{letter}' appears {count} times")

# ---------------------------------------------------------------
# Question 5: Print a 4 × 6 rectangle of # with nested loops, then a hollow one
# (# only on the border).
for r in range(4):
    for c in range(6):
        print("#", end="")
    print()
print()
for r in range(4):
    for c in range(6):
        if r == 0 or r == 3 or c == 0 or c == 5:
            print("#", end="")
        else:
            print(" ", end="")
    print()
