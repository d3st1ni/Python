# Lesson 12 - Task 12.4 (CORE) - Watchlist editor
# Start with ["Coco", "Soul", "Up"]. Add "Inside Out", replace "Soul" with "Luca", remove the first
# title with pop() and print the current list, the removed title and a sorted COPY.
# Check that sorting the copy did not change the current order.

movies = ['Coco', 'Soul', 'Up']
movies.append('Inside Out')
movies[1] = 'Luca'
removed = movies.pop(0)

print('Current:', movies)               # ['Luca', 'Up', 'Inside Out']
print('Removed:', removed)              # Coco
print('Alphabetical:', sorted(movies))  # ['Inside Out', 'Luca', 'Up']
print('Still the same order:', movies)
