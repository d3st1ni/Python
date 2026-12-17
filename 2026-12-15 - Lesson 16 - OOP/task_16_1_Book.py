class Book:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages

    def info(self):
        return f"{self.title} — {self.author} ({self.pages})"

    def is_long(self):
        return self.pages > 300


book1 = Book("La Colmena", "Camilo Jose Cela", 354)
book2 = Book("El Camino", "Miguel Delibes", 248)

print(book1.info())     # La Colmena — Camilo Jose Cela (354)
print(book1.is_long())  # True
print(book2.info())     # El Camino — Miguel Delibes (248)
print(book2.is_long())  # False

print(Book("Python", "Ann", 300).is_long())  # False
print(Book("Python", "Ann", 301).is_long())  # True
