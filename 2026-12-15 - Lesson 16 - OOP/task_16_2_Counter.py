class Counter:
    def __init__(self, start=0):
        self.value = start

    def increase(self, step=1):
        self.value += step
        return self.value

    def reset(self):
        self.value = 0


c1 = Counter(10)
c2 = Counter()

print(c1.increase(3))  # 13
print(c2.value)        # 0
print(c2.increase())   # 1
print(c2.increase(5))  # 6
print(c1.value)        # 13 -> c2 did not change c1

c1.reset()
print(c1.value)        # 0
print(c2.value)        # 6 -> reset only affects c1
