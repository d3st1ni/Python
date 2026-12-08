# Lesson 12 - Homework - Block C (PROJECT, 1 extension)

# ---------------------------------------------------------------
# Question C1: Extend the Reading List Manager with a move command: move an existing title to another
# valid position using pop() and insert().
# Bonus: prevent case-insensitive duplicates.

books = ['Dune', 'Emma', 'Ulysses']

while True:
    print('Books:', books)
    command = input('add / remove / move / quit: ').strip().lower()
    if command == 'quit':
        break
    elif command == 'add':
        title = input('Title: ').strip()
        lower_titles = [b.lower() for b in books]
        if title.lower() in lower_titles:            # bonus: no duplicates
            print('Already in the list')
        else:
            books.append(title)
    elif command == 'remove':
        title = input('Title: ').strip()
        if title in books:
            books.remove(title)
        else:
            print('Not found')
    elif command == 'move':
        title = input('Title to move: ').strip()
        if title not in books:
            print('Not found')
            continue
        position = int(input(f'New position (0-{len(books) - 1}): '))
        if position < 0 or position >= len(books):
            print('Invalid position')
            continue
        old = 0
        for i in range(len(books)):          # find the current position of the title
            if books[i] == title:
                old = i
                break
        item = books.pop(old)
        books.insert(position, item)
    else:
        print('Unknown command')

print('Final:', books)
