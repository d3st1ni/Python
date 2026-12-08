# Lesson 11 - Task 11.5 (STRETCH) - Word stats
# Split a sentence into words. Print the longest word with its length, the words joined
# with "-" and all words with a capital first letter (a loop with a text accumulator).

sentence = input("Sentence: ")
words = sentence.split()

longest = ""
for w in words:
    if len(w) > len(longest):
        longest = w
print(f"Longest: {longest} ({len(longest)})")

print("-".join(words))

capitalised = ""
for w in words:
    capitalised += w[0].upper() + w[1:] + " "
print(capitalised.strip())
