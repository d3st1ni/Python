# Dictionaries - Exercise 25 (mini-project) - Command gradebook
# Process commands until 0:
#   1 ID name   -> add (duplicate: "Duplicate ID")
#   2 ID score  -> add score 0-100 ("Unknown ID" / "Invalid score")
#   3           -> report: ID, name, average (1 decimal) or "No grades". Empty report: "No students".
# Other commands: "Unknown command". One-word names, integer scores; commands are not empty
# and are well formed. Successful additions print nothing.
# Input: 1 s1 Mia / 2 s1 80 / 2 s1 100 / 1 s2 Leo / 3 / 0  ->  s1 Mia 90.0 / s2 Leo No grades

students = {}
while True:
    parts = input().split()
    command = parts[0]
    if command == "0":
        break
    elif command == "1":
        sid = parts[1]
        if sid in students:
            print("Duplicate ID")
        else:
            students[sid] = {'name': parts[2], 'scores': []}
    elif command == "2":
        sid = parts[1]
        score = int(parts[2])
        if sid not in students:
            print("Unknown ID")
        elif score < 0 or score > 100:
            print("Invalid score")
        else:
            students[sid]['scores'].append(score)
    elif command == "3":
        if len(students) == 0:
            print("No students")
        for sid, record in students.items():
            scores = record['scores']
            if len(scores) == 0:
                print(sid, record['name'], "No grades")
            else:
                print(sid, record['name'], f"{sum(scores) / len(scores):.1f}")
    else:
        print("Unknown command")
