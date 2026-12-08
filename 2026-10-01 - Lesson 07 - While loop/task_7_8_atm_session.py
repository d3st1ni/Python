# Lesson 7 - Task 7.8 (Mini-project) - "ATM Session"
# Simulate an ATM. The balance starts at 1000. Ask for a 4-digit PIN (the correct one is 1234): after
# 3 wrong PINs print "Card blocked" and end. Once inside, repeat a menu:
# 1 - balance, 2 - withdraw (multiple of 100, not more than the balance, not more than 500 per operation),
# 3 - deposit, 0 - exit. Count the operations and print a summary at the end.

balance = 1000
attempts = 0
logged_in = False

# Loop 1: the PIN
while attempts < 3:
    pin = int(input("PIN: "))
    if pin == 1234:
        logged_in = True
        print("Welcome!")
        break
    attempts += 1
    if attempts < 3:
        print(f"Wrong PIN, {3 - attempts} tries left")

if not logged_in:
    print("Card blocked")
else:
    # Loop 2: the menu
    operations = 0
    while True:
        choice = input("1 balance | 2 withdraw | 3 deposit | 0 exit > ")
        if choice == "0":
            break
        elif choice == "1":
            print(f"Balance: {balance}")
            operations += 1
        elif choice == "2":
            amount = int(input("Amount: "))
            if amount > 500:
                print("Max 500 per withdrawal")
                continue
            if amount % 100 != 0:
                print("Multiples of 100 only")
                continue
            if amount > balance:
                print("Not enough money")
                continue
            balance -= amount
            operations += 1
            print(f"Dispensed {amount}. Balance: {balance}")
        elif choice == "3":
            amount = int(input("Amount: "))
            if amount <= 0:
                print("Amount must be positive")
                continue
            balance += amount
            operations += 1
            print(f"Deposited {amount}. Balance: {balance}")
        else:
            print("Unknown option")
    print(f"Bye. {operations} operations, final balance {balance}")
