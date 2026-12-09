# Домашние работы по Python

Домашние задания по курсу Python (1 курс магистратуры ИТМО, «Цифровые методы в гуманитарных исследованиях»).
Тимакин Юрий.

Каждая папка — одна тема курса. Внутри лежат файлы, которые сдавались преподавателю: ноутбуки Jupyter
(`.ipynb`), скрипты Python (`.py`) и блок-схемы в PDF.

## Что где лежит

| Папка | Тема | Файлы |
|---|---|---|
| `01_variables` | Переменные и простые типы данных | `variables.py` — первая версия; `variables_validated.py` — та же работа с проверкой ввода |
| `02_conditions` | Условные операторы | `conditions.ipynb`, блок-схемы `flowchart.pdf` и `flowchart_fixed.pdf` |
| `03_loops` | Циклы `while` и `for` | `loops.ipynb` |
| `04_collections` | Списки, словари и кортежи | `lists_dicts_tuples.ipynb` |
| `05_functions` | Функции и подпрограммы | `functions.ipynb` |
| `06_classes` | Классы, наследование | `classes.ipynb`, исправленная версия `classes_fixed.ipynb` |
| `07_files` | Работа с файлами, `csv` | `files.ipynb` |
| `08_sqlite` | Базы данных SQLite | `sqlite_books.py` — две связанные таблицы «авторы — книги» |
| `09_tkinter` | Графический интерфейс Tkinter | `tkinter_clicker.py` — счётчик кликов и перевод температуры |
| `10_generating_data` | Генерирование данных, `matplotlib` | `generating_data.ipynb` — кубы чисел, случайное блуждание |
| `11_loading_data` | Загрузка данных, `plotly` | `loading_data.ipynb` — карта землетрясений USGS; данные в `data/` |

## Как запустить

Ноутбуки открываются в Jupyter Notebook / JupyterLab / VS Code:

```bash
pip install jupyter matplotlib plotly
jupyter notebook
```

Скрипты запускаются напрямую:

```bash
python 01_variables/variables.py
python 08_sqlite/sqlite_books.py     # создаст books.db рядом с собой
python 09_tkinter/tkinter_clicker.py # откроет окно Tkinter
```

Ноутбуку `11_loading_data` нужны данные: файл `data/eq_data_30_day_m1.json` уже лежит в репозитории,
запускать ноутбук нужно из его папки. Карта сохраняется в `global_earthquakes.html`.

Ноутбук `10_generating_data` использует `matplotlib`, поэтому графики в нём видны прямо в выводе ячеек.
