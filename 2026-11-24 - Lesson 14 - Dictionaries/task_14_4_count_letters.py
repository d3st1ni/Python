# Lesson 14 - Task 14.4 (CORE) - Count letters
# Count the occurrences of each character in a lowercase word. Build the dictionary from
# scratch. Print it. Ignore spaces.  banana -> a: 3, b: 1, n: 2

word = input('Word: ')

counts = {}
for ch in word:
    if ch == ' ':
        continue
    counts[ch] = counts.get(ch, 0) + 1
print(counts)
