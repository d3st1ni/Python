# Tuples and Sets - Exercise 11 (class) - List, tuple, set
# Read the registered names and then n attendance lines "topic name". Topics: Python or Data; names
# of one word. Ignore case. Use a list of tuples (topic, name) and two sets of attendees.
# Report: everyone who attended, both topics, exactly one, registered but absent, unexpected
# visitors and total distinct visitors. Sort each list.
# Input: ann bob cy dan / 6 / Python Ann / python BOB / Data bob / data Cy / python ann / data Eve

registered = set(input().lower().split())
n = int(input())
logs = []
for i in range(n):
    topic, name = input().lower().split()
    logs.append((topic, name))

python_people = set()
data_people = set()
for topic, name in logs:
    if topic == "python":
        python_people.add(name)
    else:
        data_people.add(name)

attended = python_people | data_people
print("Attended:", sorted(attended))
print("Both:", sorted(python_people & data_people))
print("Exactly one:", sorted(python_people ^ data_people))
print("Absent:", sorted(registered - attended))
print("Unexpected:", sorted(attended - registered))
print("Unique visitors:", len(attended))
