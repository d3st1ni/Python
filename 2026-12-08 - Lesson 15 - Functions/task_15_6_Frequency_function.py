def count_words(text):
    counts = {}
    for word in text.lower().split():
        counts[word] = counts.get(word, 0) + 1
    return counts

a = count_words('red red blue')
b = count_words('red')
print(a)
print(b)
print(count_words(''))