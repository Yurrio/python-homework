# 1 задание

import tkinter as tk

window = tk.Tk()
window.title("Счетчик кликов")
window.geometry("300x150")
label = tk.Label(window, text = "Кликов: 0", font = ("Helvetica", 20))
label.pack(pady=20)

count = 0

def update_count():
    global count
    count += 1
    label.config(text = f"Кликов: {count}")

button = tk.Button(window, text="Нажми", command=update_count)
button.pack()

window.mainloop()


# 2 задание

import tkinter as tk

window = tk.Tk()
window.title("Конвертер температур")
window.geometry("360x230")


def convert():
    text = entry_celsius.get()
    celsius = float(text) 
    fahrenheit = celsius * 9 / 5 + 32 
    label_result.config(text = f"Фаренгейт: {fahrenheit}") 

label_hint = tk.Label(window, text = "Градусы Цельсия:", font = ("Helvetica", 14))
label_hint.pack(pady=(20, 5))

entry_celsius = tk.Entry(window, font = ("Helvetica", 16), justify = "center")
entry_celsius.pack()

label_result = tk.Label(window, text = "Фаренгейт: —", font = ("Helvetica", 18))
label_result.pack(pady=15)

button = tk.Button(window, text = "Перевести", command = convert)
button.pack()

window.mainloop()