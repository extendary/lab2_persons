<div align="center">

Московский государственный технический университет им. Н. Э. Баумана

Факультет «Инженерный бизнес и менеджмент» (ИБМ) · Кафедра ИБМ3

<br>

# Отчёт по лабораторной работе №3-4

## «Функциональные возможности языка Python»

Вариант 20

<br>

| | |
|---|---|
| Выполнил | студент группы ИБМ3-34Б Сергеев Д. |
| Проверил | Бурмистрова М. В. |

Москва, 2026

</div>

---

## Цель работы

Изучение возможностей функционального программирования в языке Python.

## Описание задания

Задание состоит из семи задач. Решение каждой задачи находится в отдельном файле пакета `lab_python_fp`. При запуске каждого файла выводятся тестовые результаты выполнения соответствующей задачи.

Номер по списку — 20, варианты задач 2, 3 и 7 определяются остатком от деления на 7: 20 mod 7 = 6 (G6, U6, P6).

### Структура проекта

```
lab_python_fp/
├── __init__.py
├── field.py          ← задача 1
├── gen_random.py     ← задача 2
├── unique.py         ← задача 3
├── sort.py           ← задача 4
├── print_result.py   ← задача 5
├── cm_timer.py       ← задача 6
├── process_data.py   ← задача 7
└── data_light.json   ← данные для задачи 7
```

Запуск выполняется из корневой папки проекта, например: `python3 lab_python_fp/field.py`.

## Задача 1. Генератор `field`

### Описание задачи

Реализовать генератор `field(items, *args)`, который выдаёт значения из списка словарей `items`. Если передан один аргумент, выдаются значения этого поля, значения `None` пропускаются. Если передано несколько аргументов, выдаются словари из этих полей: поле со значением `None` пропускается, а если все поля равны `None`, пропускается весь элемент.

Тема данных взята из лабораторной работы №2 (вариант 20): персона — студент, преподаватель, заведующий кафедрой.

### Текст программы

`lab_python_fp/field.py`

```python
def field(items, *args):
    assert len(args) > 0

    if len(args) == 1:
        key = args[0]
        for item in items:
            value = item.get(key)
            if value is not None:
                yield value
    else:
        for item in items:
            result = {}
            for key in args:
                value = item.get(key)
                if value is not None:
                    result[key] = value
            if len(result) > 0:
                yield result


if __name__ == '__main__':
    persons = [
        {'fio': 'Иванов Иван Иванович', 'age': 19, 'gender': 'м', 'role': 'студент'},
        {'fio': 'Петрова Анна Сергеевна', 'age': 45, 'gender': 'ж', 'role': 'преподаватель'},
        {'fio': 'Сидоров Пётр Ильич', 'age': None, 'gender': 'м', 'role': 'заведующий кафедрой'},
        {'fio': None, 'age': None, 'gender': 'ж', 'role': 'студент'},
    ]

    print("field(persons, 'fio'):")
    for x in field(persons, 'fio'):
        print(x)

    print("\nfield(persons, 'fio', 'age'):")
    for x in field(persons, 'fio', 'age'):
        print(x)

    print("\nfield(persons, 'fio', 'age', 'role'):")
    for x in field(persons, 'fio', 'age', 'role'):
        print(x)
```

### Экранные формы

```console
$ python3 lab_python_fp/field.py
field(persons, 'fio'):
Иванов Иван Иванович
Петрова Анна Сергеевна
Сидоров Пётр Ильич

field(persons, 'fio', 'age'):
{'fio': 'Иванов Иван Иванович', 'age': 19}
{'fio': 'Петрова Анна Сергеевна', 'age': 45}
{'fio': 'Сидоров Пётр Ильич'}

field(persons, 'fio', 'age', 'role'):
{'fio': 'Иванов Иван Иванович', 'age': 19, 'role': 'студент'}
{'fio': 'Петрова Анна Сергеевна', 'age': 45, 'role': 'преподаватель'}
{'fio': 'Сидоров Пётр Ильич', 'role': 'заведующий кафедрой'}
{'role': 'студент'}
```

## Задача 2. Генератор `gen_random`

### Описание задачи

Реализовать генератор `gen_random(num_count, begin, end)`, который выдаёт заданное количество случайных чисел в диапазоне от `begin` до `end` включительно.

**Вариант G6:** без нечётных чисел (только чётные из диапазона).

### Текст программы

`lab_python_fp/gen_random.py`

```python
import random


def gen_random(num_count, begin, end):
    first_even = begin if begin % 2 == 0 else begin + 1
    for _ in range(num_count):
        yield random.randrange(first_even, end + 1, 2)


if __name__ == '__main__':
    print('gen_random(5, 1, 3):')
    print(list(gen_random(5, 1, 3)))

    print('gen_random(10, 1, 10):')
    print(list(gen_random(10, 1, 10)))

    print('gen_random(10, -6, 6):')
    print(list(gen_random(10, -6, 6)))
```

### Экранные формы

```console
$ python3 lab_python_fp/gen_random.py
gen_random(5, 1, 3):
[2, 2, 2, 2, 2]
gen_random(10, 1, 10):
[6, 2, 4, 2, 10, 2, 10, 6, 8, 4]
gen_random(10, -6, 6):
[4, 6, 6, 0, -2, 0, -4, 2, -4, -4]
```

## Задача 3. Итератор `Unique`

### Описание задачи

Реализовать итератор `Unique(items, **kwargs)`, который принимает список или генератор и пропускает дубликаты. Параметр `ignore_case` (по умолчанию `False`) задаёт, считаются ли одинаковыми строки в разном регистре. Итератор не модифицирует возвращаемые значения.

**Вариант U6:** выдаёт не более `N` уникальных элементов (параметр `n`), после чего завершается.

### Текст программы

`lab_python_fp/unique.py`

```python
from gen_random import gen_random


class Unique(object):
    def __init__(self, items, **kwargs):
        self.ignore_case = kwargs.get('ignore_case', False)
        self.n = kwargs.get('n', None)
        self.iterator = iter(items)
        self.seen = set()

    def __next__(self):
        if self.n is not None and len(self.seen) >= self.n:
            raise StopIteration

        while True:
            item = next(self.iterator)

            if self.ignore_case and isinstance(item, str):
                key = item.lower()
            else:
                key = item

            if key not in self.seen:
                self.seen.add(key)
                return item

    def __iter__(self):
        return self


if __name__ == '__main__':
    data = [1, 1, 1, 1, 1, 2, 2, 2, 2, 2]
    print('Список', data)
    print(list(Unique(data)))

    print('\nГенератор gen_random(10, 1, 6)')
    print(list(Unique(gen_random(10, 1, 6))))

    data = ['a', 'A', 'b', 'B', 'a', 'A', 'b', 'B']
    print('\nСписок', data)
    print('ignore_case=False:', list(Unique(data)))
    print('ignore_case=True: ', list(Unique(data, ignore_case=True)))

    data = [5, 3, 5, 7, 3, 9, 1, 7, 2]
    print('\nСписок', data)
    print('без ограничения:', list(Unique(data)))
    print('n=3:            ', list(Unique(data, n=3)))

    data = ['a', 'A', 'b', 'B', 'c', 'C']
    print('\nСписок', data)
    print('n=2, ignore_case=True:', list(Unique(data, n=2, ignore_case=True)))
```

### Экранные формы

```console
$ python3 lab_python_fp/unique.py
Список [1, 1, 1, 1, 1, 2, 2, 2, 2, 2]
[1, 2]

Генератор gen_random(10, 1, 6)
[4, 6, 2]

Список ['a', 'A', 'b', 'B', 'a', 'A', 'b', 'B']
ignore_case=False: ['a', 'A', 'b', 'B']
ignore_case=True:  ['a', 'b']

Список [5, 3, 5, 7, 3, 9, 1, 7, 2]
без ограничения: [5, 3, 7, 9, 1, 2]
n=3:             [5, 3, 7]

Список ['a', 'A', 'b', 'B', 'c', 'C']
n=2, ignore_case=True: ['a', 'b']
```

## Задача 4. Сортировка по модулю

### Описание задачи

Одной строкой кода вывести массив, отсортированный по модулю в порядке убывания, с помощью функции `sorted`. Задача решена двумя способами: без lambda-функции и с lambda-функцией.

### Текст программы

`lab_python_fp/sort.py`

```python
data = [4, -30, 100, -100, 123, 1, 0, -1, -4]

if __name__ == '__main__':
    result = sorted(data, key=abs, reverse=True)
    print(result)

    result_with_lambda = sorted(data, key=lambda x: abs(x), reverse=True)
    print(result_with_lambda)
```

### Экранные формы

```console
$ python3 lab_python_fp/sort.py
[123, 100, -100, -30, 4, -4, 1, -1, 0]
[123, 100, -100, -30, 4, -4, 1, -1, 0]
```

## Задача 5. Декоратор `print_result`

### Описание задачи

Реализовать декоратор `print_result`, который вызывает функцию, печатает её имя и результат и возвращает результат. Список выводится в столбик, словарь — в столбик в виде `ключ = значение`.

### Текст программы

`lab_python_fp/print_result.py`

```python
def print_result(func):
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        print(func.__name__)

        if isinstance(result, list):
            for item in result:
                print(item)
        elif isinstance(result, dict):
            for key, value in result.items():
                print(key, '=', value)
        else:
            print(result)

        return result
    return wrapper


@print_result
def test_1():
    return 1


@print_result
def test_2():
    return 'iu5'


@print_result
def test_3():
    return {'a': 1, 'b': 2}


@print_result
def test_4():
    return [1, 2]


if __name__ == '__main__':
    print('!!!!!!!!')
    test_1()
    test_2()
    test_3()
    test_4()
```

### Экранные формы

```console
$ python3 lab_python_fp/print_result.py
!!!!!!!!
test_1
1
test_2
iu5
test_3
a = 1
b = 2
test_4
1
2
```

## Задача 6. Контекстные менеджеры `cm_timer_1` и `cm_timer_2`

### Описание задачи

Написать два контекстных менеджера, которые считают время работы блока кода и выводят его на экран: `cm_timer_1` — на основе класса, `cm_timer_2` — с использованием библиотеки `contextlib`.

### Текст программы

`lab_python_fp/cm_timer.py`

```python
import time
from contextlib import contextmanager
from time import sleep


class cm_timer_1:
    def __enter__(self):
        self.start = time.time()
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        print('time: {:.1f}'.format(time.time() - self.start))


@contextmanager
def cm_timer_2():
    start = time.time()
    try:
        yield
    finally:
        print('time: {:.1f}'.format(time.time() - start))


if __name__ == '__main__':
    print('cm_timer_1, sleep(5.5):')
    with cm_timer_1():
        sleep(5.5)

    print('cm_timer_2, sleep(2.5):')
    with cm_timer_2():
        sleep(2.5)
```

### Экранные формы

```console
$ python3 lab_python_fp/cm_timer.py
cm_timer_1, sleep(5.5):
time: 5.5
cm_timer_2, sleep(2.5):
time: 2.5
```

## Задача 7. Обработка данных о вакансиях

### Описание задачи

Используя написанные ранее инструменты, обработать файл `data_light.json` со списком вакансий. Функции `f1`–`f4` вызываются цепочкой `f4(f3(f2(f1(data))))`, результат каждой печатается декоратором `@print_result`, время работы цепочки выводит `cm_timer_1`. Функции `f1`–`f3` записаны в одну строку, `f4` — в три строки. Путь к файлу передаётся при запуске программы.

**Вариант P6:**

- `f1` — уникальные названия профессий, содержащие «программист» или «разработчик» (без учёта регистра), по убыванию длины, затем по алфавиту;
- `f2` — с помощью `filter` оставить названия, начинающиеся с «программист» или «разработчик» (`startswith` с кортежем);
- `f3` — с помощью `map` добавить к каждому названию « с опытом Python»;
- `f4` — с помощью `zip` добавить к каждому названию зарплату, `random.seed(42)`, последним элементом списка — строка «Средняя зарплата: N руб.».

### Текст программы

`lab_python_fp/process_data.py`

```python
import json
import os
import random
import sys

from cm_timer import cm_timer_1
from field import field
from gen_random import gen_random
from print_result import print_result
from unique import Unique

if len(sys.argv) > 1:
    path = sys.argv[1]
else:
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data_light.json')

with open(path, encoding='utf-8') as f:
    data = json.load(f)


@print_result
def f1(arg):
    return sorted(Unique(filter(lambda x: 'программист' in x.lower() or 'разработчик' in x.lower(), field(arg, 'job-name')), ignore_case=True), key=lambda x: (-len(x), x.lower()))


@print_result
def f2(arg):
    return list(filter(lambda x: x.lower().startswith(('программист', 'разработчик')), arg))


@print_result
def f3(arg):
    return list(map(lambda x: x + ' с опытом Python', arg))


@print_result
def f4(arg):
    random.seed(42)
    salaries = list(gen_random(len(arg), 100000, 200000))
    return ['{}, зарплата {} руб.'.format(name, salary) for name, salary in zip(arg, salaries)] + ['Средняя зарплата: {} руб.'.format(round(sum(salaries) / len(salaries)))]


if __name__ == '__main__':
    with cm_timer_1():
        f4(f3(f2(f1(data))))
```

### Экранные формы

```console
$ python3 lab_python_fp/process_data.py lab_python_fp/data_light.json
f1
Программистр-разработчик  информационных систем
Веб - программист (PHP, JS) / Web разработчик
Инженер-программист (Орехово-Зуевский филиал)
Разработчик импульсных источников питания
Инженер-электронщик (программист АСУ ТП)
Инженер-программист (Клинский филиал)
Нужен разработчик ТУ ( нуменклатуры )
Программист/ технический специалист
Инженер-программист САПОУ (java)
Разработчик мобильных приложений
Системный программист (C, Linux)
Инженер-программист 1 категории
Программист / Senior Developer
Программист/ Junior Developer
Инженер - программист АСУ ТП
Ведущий инженер-программист
Разработчик СВЧ аппаратуры
Помощник веб-программиста
Инженер-программист ПЛИС
Инженер разработчик РЭА
Инженер-программист ККТ
Программист С++/С#/Java
JavaScript разработчик
инженер - программист
Ведущий программист
инженер-программист
педагог программист
Старший программист
Web-программист
web-разработчик
Веб-программист
Программист С++
1С программист
Программист 1С
Программист C#
Программист
f2
Программистр-разработчик  информационных систем
Разработчик импульсных источников питания
Программист/ технический специалист
Разработчик мобильных приложений
Программист / Senior Developer
Программист/ Junior Developer
Разработчик СВЧ аппаратуры
Программист С++/С#/Java
Программист С++
Программист 1С
Программист C#
Программист
f3
Программистр-разработчик  информационных систем с опытом Python
Разработчик импульсных источников питания с опытом Python
Программист/ технический специалист с опытом Python
Разработчик мобильных приложений с опытом Python
Программист / Senior Developer с опытом Python
Программист/ Junior Developer с опытом Python
Разработчик СВЧ аппаратуры с опытом Python
Программист С++/С#/Java с опытом Python
Программист С++ с опытом Python
Программист 1С с опытом Python
Программист C# с опытом Python
Программист с опытом Python
f4
Программистр-разработчик  информационных систем с опытом Python, зарплата 183810 руб.
Разработчик импульсных источников питания с опытом Python, зарплата 114592 руб.
Программист/ технический специалист с опытом Python, зарплата 103278 руб.
Разработчик мобильных приложений с опытом Python, зарплата 197196 руб.
Программист / Senior Developer с опытом Python, зарплата 136048 руб.
Программист/ Junior Developer с опытом Python, зарплата 132098 руб.
Разработчик СВЧ аппаратуры с опытом Python, зарплата 129256 руб.
Программист С++/С#/Java с опытом Python, зарплата 118288 руб.
Программист С++ с опытом Python, зарплата 196530 руб.
Программист 1С с опытом Python, зарплата 113434 руб.
Программист C# с опытом Python, зарплата 188696 руб.
Программист с опытом Python, зарплата 197080 руб.
Средняя зарплата: 150859 руб.
time: 0.0
```

## Вывод

В ходе работы изучены функциональные возможности языка Python: генераторы (`yield`) и ленивые вычисления, итераторы и протокол итерации (`__iter__`, `__next__`, `StopIteration`), функции высшего порядка (`sorted`, `filter`, `map`, `zip`) и lambda-функции, декораторы, контекстные менеджеры на основе класса и с помощью `contextlib`. Написанные инструменты объединены в цепочку функций для обработки реального набора данных о вакансиях.
