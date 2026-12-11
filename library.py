import sys

# 1. Базовый класс для всех ошибок фильтрации и сортировки
class QueryValidationError(Exception):
    """Базовый класс ошибки при обработке запроса."""
    pass


# 2. Дочерние классы конкретных ошибок
class EmptyFilterTextError(QueryValidationError):
    """Ошибка: не передан текст фильтра."""
    def __init__(self, message="Не передан текст фильтра"):
        super().__init__(message)


class InvalidCommandError(QueryValidationError):
    """Ошибка: передана кривая команда."""
    def __init__(self, command=""):
        message = f"Передана кривая команда: '{command}'" if command else "Передана кривая команда"
        super().__init__(message)


class InvalidSortParamError(QueryValidationError):
    """Ошибка: передан кривой параметр сортировки."""
    def __init__(self, sort_param=""):
        message = f"Передан кривой параметр сортировки: '{sort_param}'" if sort_param else "Передан кривой параметр сортировки"
        super().__init__(message)


books: dict[str, str] = {
    '1984': 'Джордж Оруэлл',
    'Скотный двор': 'Джордж Оруэлл',
    'Мастер и Маргарита': 'Михаил Булгаков',
    'Белая гвардия': 'Михаил Булгаков',
    'Преступление и наказание': 'Фёдор Достоевский',
}


def main():
    # Проверяем, передан ли основной параметр action
    if len(sys.argv) < 2:
        raise InvalidCommandError
    
    action = sys.argv[1]

    if action == "filter":
        if len(sys.argv) < 3 or not sys.argv[2].strip():
            raise EmptyFilterTextError        
        query = sys.argv[2].lower()
        
        # Фильтруем элементы словаря (пары книга, автор) по вхождению подстроки
        filtered_items = filter(
            lambda item: query in item[0].lower() or query in item[1].lower(),
            books.items()
        )
        
        # Формируем список строк с помощью map
        result = list(map(lambda item: f"{item[0]} — {item[1]}", filtered_items))
        print(result)

    elif action == "sort":
        if len(sys.argv) < 3 or sys.argv[2] not in ("book", "author"):
            raise InvalidSortParamError            
        sort_by = sys.argv[2]
        
        # Сначала готовим список строк "Книга — Автор" с помощью map
        formatted_books = list(map(lambda item: f"{item[0]} — {item[1]}", books.items()))
        
        # Сортируем подготовленный список строк
        if sort_by == "book":
            # Сортировка по названию книги (левая часть до " — ")
            result = sorted(formatted_books, key=lambda s: s.split(" — ")[0])
        else:
            # Сортировка по автору (правая часть после " — ")
            result = sorted(formatted_books, key=lambda s: s.split(" — ")[1])
            
        print(result)
    else:
        raise InvalidCommandError(action)

if __name__ == "__main__":
    try:
        main()
    except EmptyFilterTextError as exc:
        print(exc)
    except InvalidCommandError as exc:
        print(exc)
    except InvalidSortParamError as exc:
        print(exc)
    except QueryValidationError as exc:
        print(exc)






# books_name: list[str] = list(books.keys())
# print(f"Books list: {books_name}")
# authors = list(set(books.values()))
# print(f"Unique authors: {authors}")
