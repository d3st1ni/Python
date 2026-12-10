def average(score):
    if not score:
        return False
    return sum(score) / len(score)


print(average([80, 100]))
print([])