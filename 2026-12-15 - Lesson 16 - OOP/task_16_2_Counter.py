class Counter:
    def __init__(self, start = 0):
        self.value = start
            
    def increase(self, step = 1):
        self.value += step
        return self.value
        
    def reset(self):
        self.value = 0

a = Counter(10)
b = Counter()
print(a.value)
print(a.increase(3))
a.reset()
print(a.value)
print()
print(b.value)
print(b.increase(3))
b.reset()
print(b.value)