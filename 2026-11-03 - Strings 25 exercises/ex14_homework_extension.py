# Strings - Exercise 14 (homework) - split, find
# A file path is given. The parts are separated by / and the file name has at least
# one dot. Print the name without its last extension, then the extension.
# Input: docs/report.final.pdf  ->  Output: report.final / pdf

path = input()
filename = path.split("/")[-1]

# we look for the LAST dot: we keep jumping with find(".", start)
last_dot = filename.find(".")
next_dot = filename.find(".", last_dot + 1)
while next_dot != -1:
    last_dot = next_dot
    next_dot = filename.find(".", last_dot + 1)

print(filename[:last_dot])
print(filename[last_dot + 1:])
