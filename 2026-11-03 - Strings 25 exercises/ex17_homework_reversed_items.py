# Strings - Exercise 17 (homework) - split, strip, join
# A line has items separated by semicolons; some may be only spaces. Strip each
# item, drop the empty ones and print the rest in reverse order joined with
# " / ". At least one is non-empty.
# Input: " red; ;  blue ;green;  "  ->  Output: green / blue / red

items = input().split(";")
result = ""
for item in items[::-1]:
    item = item.strip()
    if item != "":
        if result != "":
            result += " / "
        result += item
print(result)
