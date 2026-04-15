import csv

# ============ ЗАДАНИЕ 1 ============
def get_books(filename):
    """
    Читает CSV файл и возвращает список списков
    """
    books = []
    
    # Открываем файл для чтения
    with open(filename, 'r', encoding='utf-8') as file:
        # Создаём reader с разделителем |
        reader = csv.reader(file, delimiter='|')
        
        # Пропускаем заголовок (первую строку)
        next(reader)
        
        # Читаем каждую строку
        for row in reader:
            isbn = row[0]           # ISBN
            title = row[1]          # Название
            author = row[2]         # Автор
            quantity = int(row[3])  # Количество (превращаем в число)
            price = float(row[4])   # Цена (превращаем в число)
            
            # Добавляем книгу в список
            books.append([isbn, title, author, quantity, price])
    
    return books


# ============ ЗАДАНИЕ 2 ============
def filtered_books(books, substring):
    """
    Фильтрует книги по подстроке в названии
    и объединяет название и автора в одну строку
    """
    result = []
    
    # Перебираем все книги
    for book in books:
        isbn = book[0]      # ISBN
        title = book[1]     # Название
        author = book[2]    # Автор
        quantity = book[3]  # Количество
        price = book[4]     # Цена
        
        # Проверяем, есть ли подстрока в названии (не важно, большие или маленькие буквы)
        if substring.lower() in title.lower():
            # Объединяем название и автора через запятую
            title_author = title + ", " + author
            
            # Добавляем отфильтрованную книгу
            result.append([isbn, title_author, quantity, price])
    
    return result


# ============ ЗАДАНИЕ 3 ============
def calculate_total(filtered_books_list):
    """
    Считает общую стоимость: количество * цена
    Возвращает список кортежей (isbn, общая_стоимость)
    """
    result = []
    
    # Перебираем отфильтрованные книги
    for book in filtered_books_list:
        isbn = book[0]      # ISBN
        quantity = book[2]  # Количество
        price = book[3]     # Цена
        
        # Считаем общую стоимость
        total = quantity * price
        
        # Добавляем кортеж (isbn, total)
        result.append((isbn, total))
    
    return result


# ============ ЗАПУСК ПРОГРАММЫ ============
if __name__ == "__main__":
    
    # Выполняем задание 1
    print("=" * 50)
    print("ЗАДАНИЕ 1: Читаем файл books.csv")
    print("=" * 50)
    
    books = get_books("books.csv")
    print("Результат:")
    for book in books:
        print(book)
    
    print("\n" + "=" * 50)
    print("ЗАДАНИЕ 2: Ищем книги со словом 'python'")
    print("=" * 50)
    
    # Выполняем задание 2
    filtered = filtered_books(books, "python")
    print("Результат:")
    for book in filtered:
        print(book)
    
    print("\n" + "=" * 50)
    print("ЗАДАНИЕ 3: Считаем общую стоимость")
    print("=" * 50)
    
    # Выполняем задание 3
    totals = calculate_total(filtered)
    print("Результат:")
    for item in totals:
        print(item)