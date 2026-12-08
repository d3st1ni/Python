# Lesson 13 - Homework - Apply and combine (H4-H6)

# ---------------------------------------------------------------
# Question H4: Compare three skill groups. a={"python","git","sql"}; b={"git","sql","linux"};
# c={"git","web"}. Print the skills common to all three and those only in a.
# Expected: ["git"] and ["python"].
a = {"python", "git", "sql"}
b = {"git", "sql", "linux"}
c = {"git", "web"}
print(sorted(a & b & c))
print(sorted(a - b - c))

# ---------------------------------------------------------------
# Question H5: Vocabulary overlap. Compare "python makes code clear" and "clear code helps teams" as sets
# of lowercase words. Score = 100 × common / combined. For two empty texts, 100%.
# Expected: 33.3%. Also print the common words.
text1 = "python makes code clear"
text2 = "clear code helps teams"
w1 = set(text1.lower().split())
w2 = set(text2.lower().split())
common = w1 & w2
combined = w1 | w2
score = 100.0 if len(combined) == 0 else 100 * len(common) / len(combined)
print('Common:', sorted(common))
print(f'Overlap: {score:.1f}%')

# ---------------------------------------------------------------
# Question H6: Seats booked repeatedly. Bookings: [(1,2), (1,3), (1,2), (2,1), (1,3), (1,3)].
# Use sets of seat tuples. Report the unique seats, the repeated seats and the extra records.
# Expected: 3 unique seats; 2 repeated seats; 3 extra records.
bookings = [(1, 2), (1, 3), (1, 2), (2, 1), (1, 3), (1, 3)]
seen = set()
repeated = set()
for seat in bookings:
    if seat in seen:
        repeated.add(seat)
    seen.add(seat)
print('Unique seats:', len(seen))
print('Repeated seats:', len(repeated), sorted(repeated))
print('Extra records:', len(bookings) - len(seen))
