# Strings - Exercise 05 (class) - split, join
# A line of two or more space-separated words is given. Print the words in reverse order,
# separated by one space, without changing the order of letters inside each word.
# Input: one two three four  ->  Output: four three two one

words = input().split()
print(" ".join(words[::-1]))
