books = {
    '1984': 'Джордж Оруэлл',
    'Скотный двор': 'Джордж Оруэлл',
    'Мастер и Маргарита': 'Михаил Булгаков',
    'Белая гвардия': 'Михаил Булгаков',
    'Преступление и наказание': 'Фёдор Достоевский',
}

books_name = list(books.keys())
print(f"Books list: {books_name}")
authors = list(set(books.values()))
print(f"Unique authors: {authors}")
