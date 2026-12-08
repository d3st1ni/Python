# Strings - Exercise 09 (class) - split, strip, join
# A non-empty line of comma-separated tags is given. There may be spaces around them, but
# no tag is empty. Strip the spaces from each tag. Print the number of tags and
# then the tags joined with " | ", keeping the order.
# Input: "  Java, Python  ,  C++ "  ->  Output: 3 / Java | Python | C++

tags = input().split(",")

result = ""
for tag in tags:
    if result != "":
        result += " | "
    result += tag.strip()

print(len(tags))
print(result)
