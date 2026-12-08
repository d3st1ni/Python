# Control Work 2 Prep - Part B - Task 1: text -> split -> clean -> join -> search
# Similar example: read a line of words, remove the ! from each word, join them with dashes and find the
# first occurrence of "blue".
# Input: "  red! blue green!"  ->  red-blue-green / 4

text = input()
words = text.strip().split()
clean = []
for word in words:
    clean.append(word.replace("!", ""))
result = "-".join(clean)
print(result)
print(result.find("blue"))      # search in the final string, not in the input
