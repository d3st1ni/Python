# Tuples and Sets - Exercise 25 (advanced) - List, tuples, sets
# Read the registered names and then n records "course name". Course: Python, Data or Web. Ignore
# case. Build a list of tuples and a set of attendees per course. Print sorted lists of:
# who attended anything, at least two courses, all three, exactly one, registered but absent and
# unregistered visitors.
# Input: ann bob cy dan eve / 7 / Python Ann / Data Bob / Web Bob / Python Cy / Data Cy / Web Cy / Web Finn

registered = set(input().lower().split())
n = int(input())
logs = []
for i in range(n):
    course, name = input().lower().split()
    logs.append((course, name))

python_set = set()
data_set = set()
web_set = set()
for course, name in logs:
    if course == "python":
        python_set.add(name)
    elif course == "data":
        data_set.add(name)
    else:
        web_set.add(name)

attended = python_set | data_set | web_set
at_least_two = (python_set & data_set) | (python_set & web_set) | (data_set & web_set)
all_three = python_set & data_set & web_set
exactly_one = attended - at_least_two

print("Attended:", sorted(attended))
print("At least two:", sorted(at_least_two))
print("All three:", sorted(all_three))
print("Exactly one:", sorted(exactly_one))
print("Absent:", sorted(registered - attended))
print("Unregistered:", sorted(attended - registered))
