# Предложите пользователю ввести его имя и фамилию, после чего выведите приветственное сообщение.Hello [имя] [фамилия].
name = input("Введите свое имя: ")
surname = input("Введите свою фамилию: ")
print("Hello,", name, surname)


# Напишите программу, которая предлагает ввести промежуток времени в днях, а потом выводит количество часов, минут и секунд в этом промежутке.
days = int(input("Введите количество дней: "))
hours = days * 24
minutes = hours * 60
seconds = minutes * 60
print("Количество часов в промежутке:", hours)
print("Количество минут в промежутке:", minutes)
print("Количество секунд в промежутке:", seconds)

# Предложите пользователю ввести первую строку какого-нибудь стихотворения, выведите длину строки. Запросите начальную и конечную позицию и выведите только эту часть строки (не забудьте, что в Python нумерация индексов начинается с 0, а не с 1).
def input_number(prompt, start, end):
    while True: # Добавил проверку ввода
        try:
            position = int(input(prompt)) - 1
            if position < start or position > end: # Первое число должно быть меньше второго
                print("Неверная позиция")
                continue
            break
        except ValueError:
            print("Неверный ввод") # Если ввести не число
    return position

verse = input("Введите строку стихотворения: ")
verseLength = len(verse)
print("Длина строки: ", verseLength)

while verseLength == 0:
    print("Строка пустая")
    verse = input("Введите строку стихотворения: ")
    verseLength = len(verse) # Чтобы нельзя было ничего не ввести

start_position = input_number("Введите позицию первого символа: ", 0, verseLength - 1)
end_position = input_number("Введите позицию последнего символа: ", start_position, verseLength - 1)

print(verse[start_position:end_position + 1]) 