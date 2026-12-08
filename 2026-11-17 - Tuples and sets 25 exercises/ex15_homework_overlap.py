# Tuples and Sets - Exercise 15 (homework) - Set operations
# Read two lines of text. Create sets of lowercase words with split(). Print the common ones and
# distinct shared words / distinct words from either text. If both texts
# are empty, the overlap is 100.0%. One decimal.
# Input: python makes code clear / clear code helps teams  ->  Common: ['clear', 'code'] / Overlap: 33.3%

a = set(input().lower().split())
b = set(input().lower().split())

common = a & b
either = a | b
overlap = 100.0 if len(either) == 0 else 100 * len(common) / len(either)

print("Common:", sorted(common))
print(f"Overlap: {overlap:.1f}%")
