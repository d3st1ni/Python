def average(scores):
    if not scores:
        return None
    return sum(scores) / len(scores)

def summary(scores):
    if not scores:
        highest = None
    else:
        highest = max(scores)
    return {
        'count': len(scores),
        'average': average(scores),
        'highest': highest
    }

print(summary([80, 100]))
print(summary([]))