# Lesson 12 - Task 12.5 (STRETCH) - Leaderboard
# With 12, 20, 12, 9, 15: print the scores from highest to lowest, but keep the original.
# In a separate copy remove only ONE lowest score.

scores = [12, 20, 12, 9, 15]

ranking = sorted(scores, reverse=True)
copy = scores.copy()
copy.remove(min(copy))

print('Original:', scores)
print('Ranking:', ranking)
print('After drop:', copy)
