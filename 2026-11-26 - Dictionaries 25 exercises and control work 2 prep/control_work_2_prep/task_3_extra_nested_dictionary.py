# Control Work 2 Prep - Part B - Task 3 (extra practice): nested dictionaries, follow the keys
# Trace: the first lookup returns an inner dictionary; get() gives 0 for a missing key;
# the second loop adds up the values.  Output: Mon 8

data = {"Mon": {"tea": 2, "juice": 1}}
day = data["Mon"]
day["tea"] = day.get("tea", 0) + 3
day["water"] = day.get("water", 0) + 2

for label, counts in data.items():
    total = 0
    for qty in counts.values():
        total += qty
    print(label, total)
