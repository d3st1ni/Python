# Control Work 2 Prep - Part A: six snippets, trace before answering
# Q1 string indexes and slices · Q2 methods and searching · Q3 list mutation and sorting ·
# Q4 comprehension and slicing · Q5 tuple and set operations · Q6 dictionary loops / nested values
# (Practice example, not the exam one. Quotes and brackets only where print() shows them.)

s = "winter"
print(s[1:5:2], s[-1])          # it r
a = [2, 4, 2]
a.remove(2)                     # removes only the FIRST 2
print(a)                        # [4, 2]

# One more of each type, for practice:
print("a-b-c".split("-"), "hello".find("l"))       # ['a', 'b', 'c'] 2
nums = [5, 1, 4]
nums.sort()
print(nums, [n * 2 for n in nums if n > 1][::-1])   # [1, 4, 5] [10, 8]
print(sorted({1, 2, 3} ^ {3, 4}), (1, 2) + (3,))    # [1, 2, 4] (1, 2, 3)
data = {"A": {"x": [1, 2]}}
print(data["A"]["x"][-1], len(data))                # 2 1
