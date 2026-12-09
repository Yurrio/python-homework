import sqlite3

# Подключаемся к базе (файл books.db создастся сам, если его нет)
con = sqlite3.connect("books.db")
cur = con.cursor()

con.execute("PRAGMA foreign_keys = ON")

# Две таблицы, Books.Author_id ссылается на Authors.id
cur.executescript("""
CREATE TABLE IF NOT EXISTS Authors (
    id BIGINT PRIMARY KEY,
    First_Name VARCHAR(50) NOT NULL,
    Last_Name VARCHAR(50) NOT NULL,
    Birth_Year INT,
    Death_Year INT,
    Bio TEXT
);

CREATE TABLE IF NOT EXISTS Books (
    id BIGINT PRIMARY KEY,
    Title VARCHAR(255) NOT NULL,
    Published_date INT,
    Author_id BIGINT NOT NULL,
    FOREIGN KEY (Author_id) REFERENCES Authors(id)
);
""")

# Японские писатели; у Мураками вместо года смерти None, потому что он жив
authors = [
    (1, "Сосэки", "Нацумэ", 1867, 1916, "Классик новой японской литературы"),
    (2, "Рюноскэ", "Акутагава", 1892, 1927, "Мастер короткого рассказа"),
    (3, "Ясунари", "Кавабата", 1899, 1972, "Лауреат Нобелевской премии по литературе"),
    (4, "Харуки", "Мураками", 1949, None, "Современный писатель и переводчик"),
    (5, "Юкио", "Мисима", 1925, 1970, "Писатель, драматург, эссеист")
]

# Книги, последнее число в каждой строке - id автора
books = [(1, "Ваш покорный слуга кот", 1905, 1), (2, "Сердце", 1914, 1),
         (3, "Расёмон", 1915, 2), (4, "В чаще", 1922, 2),
         (5, "Снежная страна", 1948, 3), (6, "Тысяча журавлей", 1952, 3),
         (7, "Охота на овец", 1982, 4), (8, "Норвежский лес", 1987, 4),
         (9, "Кафка на пляже", 2002, 4), (10, "Золотой храм", 1956, 5)]

cur.executemany("INSERT INTO Authors VALUES (?, ?, ?, ?, ?, ?)", authors)
cur.executemany("INSERT INTO Books VALUES (?, ?, ?, ?)", books)
con.commit()

# Задание 2. Выводим данные на экран
def show_authors():
    print("\nАвторы:")
    for author in cur.execute("SELECT * FROM Authors"):
        print(author)

def show_books():
    print("\nКниги:")
    for book in cur.execute("SELECT * FROM Books"):
        print(book)

# Задание 3. Добавляем данные
def add_author():
    author_id = int(input("Введите id автора: "))
    first_name = input("Введите имя: ")
    last_name = input("Введите фамилию: ")
    birth_year = int(input("Введите год рождения: "))

    # год смерти может быть пустым, тогда в базу пишем None
    death_year = input("Введите год смерти (если жив, оставьте пустым): ")
    if death_year == "":
        death_year = None
    else:
        death_year = int(death_year)

    bio = input("Введите биографию: ")
    cur.execute("INSERT INTO Authors VALUES (?, ?, ?, ?, ?, ?)",
                (author_id, first_name, last_name, birth_year, death_year, bio))
    con.commit()
    print("Автор добавлен")

def add_book():
    book_id = int(input("Введите id книги: "))
    title = input("Введите название книги: ")
    published_date = int(input("Введите год публикации: "))
    author_id = int(input("Введите id автора: "))
    cur.execute("INSERT INTO Books VALUES (?, ?, ?, ?)",
                (book_id, title, published_date, author_id))
    con.commit()
    print("Книга добавлена")

# Задание 4. Меню программы
print("\nМеню программы:")
print("1) Отобразить данные об авторах;")
print("2) Отобразить данные о книгах;")
print("3) Добавить нового автора;")
print("4) Добавить новую книгу;")

choice = input("Введите соответствующее число (1-4): ")

if choice == "1":
    show_authors()
elif choice == "2":
    show_books()
elif choice == "3":
    add_author()
elif choice == "4":
    add_book()
else:
    print("Введено неверное значение")

con.close()