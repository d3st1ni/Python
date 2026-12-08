# Lesson 13 - Task 13.3 (STRETCH) - Keep the best record
# With the same records, find the highest score without sorting. On a tie, the first
# person. Handle the empty list.  Expected: Dina 91. Empty list: No records.

records = [("Amina", 82), ("Boris", 57), ("Dina", 91)]

if len(records) == 0:
    print("No records")
else:
    best_name, best_score = records[0]
    for name, score in records:
        if score > best_score:          # only > : on a tie the first one stays
            best_name, best_score = name, score
    print(best_name, best_score)
