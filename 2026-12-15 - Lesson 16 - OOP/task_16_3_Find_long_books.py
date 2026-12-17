class Book:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages

    def info(self):
        return f"{self.title} — {self.author} ({self.pages})"

    def is_long(self):
        return self.pages > 300


def long_titles(books):
    titles = []
    for book in books:
        if book.is_long():
            titles.append(book.title)
    return titles


books = [Book("A", "X", 300), Book("B", "Y", 400)]
print(long_titles(books))  # ['B']
print(long_titles([]))     # []

library = [
    Book("La Colmena", "Camilo Jose Cela", 354),
    Book("El Camino", "Miguel Delibes", 248),
    Book("Don Quijote", "Miguel de Cervantes", 1250),
]
print(long_titles(library))  # ['La Colmena', 'Don Quijote']
print(len(library))          # 3 -> the list was not modified
