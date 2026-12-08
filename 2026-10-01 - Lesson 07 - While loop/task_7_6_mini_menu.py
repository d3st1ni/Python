# Lesson 7 - Task 7.6 - Mini menu
# Show a menu: 1 - add a number to the total, 2 - show the total, 3 - reset, 0 - quit.
# Repeat until 0. Unknown options print "Unknown option" and the menu again.

total = 0                  # accumulator created before the loop
while True:
    print("1 - add a number | 2 - show total | 3 - reset | 0 - exit")
    choice = input("> ")
    if choice == "1":
        total += float(input("Number: "))
    elif choice == "2":
        print(f"Total: {total}")
    elif choice == "3":
        total = 0
        print("Reset")
    elif choice == "0":
        print("Bye")
        break
    else:
        print("Unknown option")
