# Strings - Exercise 11 (class) - combined methods
# A line has exactly three key=value fields separated by semicolons. Keys and values are not
# empty and there may be spaces around the fields or the =. In values, _ means a
# space. Print each field on a line as "key: value", with no extra spaces and replacing _ with a
# space.
# Input: "  code=AB_12 ; city= New_York ; status= in_progress  "
# Output: code: AB 12 / city: New York / status: in progress

fields = input().split(";")
for field in fields:
    eq = field.find("=")
    key = field[:eq].strip()
    value = field[eq + 1:].strip().replace("_", " ")
    print(key + ": " + value)
