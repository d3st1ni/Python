# Tuples and Sets - Exercise 06 (class)
# Read five lines: existing names; ONE new name; several names to add; a name to discard
# safely; and a name that surely exists and must be removed. Use add(), update(), discard(), remove()
# in that order. Print the final names in alphabetical order.
# Input: ann bob / cy / bob dan / eve / ann  ->  Guests: ['bob', 'cy', 'dan']

guests = set(input().split())
guests.add(input())
guests.update(input().split())
guests.discard(input())
guests.remove(input())
print("Guests:", sorted(guests))
