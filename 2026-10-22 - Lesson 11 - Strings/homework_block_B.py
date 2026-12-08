# Lesson 11 - Homework - Block B (for a higher grade, 2 tasks)

# ---------------------------------------------------------------
# Question 1: Count the words that start with a vowel, then print the sentence with the word order
# reversed (words[::-1] and join).
sentence = input("Sentence: ")
words = sentence.split()
count = 0
for w in words:
    if w[0].lower() in "aeiou":
        count += 1
print("Words starting with a vowel:", count)
print(" ".join(words[::-1]))

# ---------------------------------------------------------------
# Question 2: All occurrences: print every position where a substring appears using
# find(sub, start) in a while loop, and the total.
text = input("Text: ")
sub = input("Substring: ")
total = 0
pos = text.find(sub)
while pos != -1:
    print("Found at", pos)
    total += 1
    pos = text.find(sub, pos + 1)
print("Total:", total)
