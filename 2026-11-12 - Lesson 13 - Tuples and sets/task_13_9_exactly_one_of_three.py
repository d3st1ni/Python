# Lesson 13 - Task 13.9 (STRETCH) - Exactly one of THREE
# a={"ann","bob"}; b={"bob","cy"}; c={"bob","dan"}. Find the members of exactly one group and
# then those in all three.  Exactly one: ann, cy, dan. All three: bob.
# Careful: a ^ b ^ c does NOT work (it would include whoever is in all three).

a = {"ann", "bob"}
b = {"bob", "cy"}
c = {"bob", "dan"}

exactly_one = (a - b - c) | (b - a - c) | (c - a - b)
all_three = a & b & c

print("Exactly one:", sorted(exactly_one))
print("All three:", sorted(all_three))
