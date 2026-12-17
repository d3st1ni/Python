class Wallet:
    def __init__(self, balance=0):
        self._balance = max(0, balance)

    @property
    def balance(self):
        return self._balance

    def deposit(self, amount):
        if amount <= 0:
            return False
        self._balance += amount
        return True

    def withdraw(self, amount):
        if amount <= 0 or amount > self._balance:
            return False
        self._balance -= amount
        return True


w = Wallet(100)
print(w.withdraw(120))  # False
print(w.balance)        # 100
print(w.withdraw(30))   # True
print(w.balance)        # 70

print(w.deposit(50))    # True
print(w.balance)        # 120
print(w.deposit(0))     # False
print(w.deposit(-5))    # False
print(w.withdraw(-10))  # False
print(w.balance)        # 120

print(w.withdraw(120))  # True -> the whole balance
print(w.balance)        # 0

print(Wallet(-50).balance)  # 0
print(Wallet().balance)     # 0

# w.balance = 1000  # AttributeError: balance is a read-only property
