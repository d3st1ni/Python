def with_bonus(scores, bonus):
    result = []
    for s in scores:
        result.append(min(s + bonus, 100))
    return result

original = [80, 98]
new = with_bonus(original, 5)
print(new)
print(original)
print(with_bonus([], 5))