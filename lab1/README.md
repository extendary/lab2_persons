<div align="center">

Московский государственный технический университет им. Н. Э. Баумана

Факультет «Инженерный бизнес и менеджмент» (ИБМ) · Кафедра ИБМ3

<br>

# Отчёт по лабораторной работе №1

## «Основные конструкции языка Python»

<br>

| | |
|---|---|
| Выполнил | студент группы ИБМ3-34Б Сергеев Д. |
| Проверил | Бурмистрова М. В. |

Москва, 2026

</div>

---

## Цель работы

Изучение основных конструкций языка Python.

## Описание задания

Разработать программы для решения биквадратного уравнения A·x⁴ + B·x² + C = 0 в виде консольных приложений:

- на языке Python с использованием процедурной парадигмы — `lab1.py`;
- на языке C++ с использованием ООП — `lab1.cpp`.

Программа вводит с клавиатуры коэффициенты A, B, C, вычисляет дискриминант и действительные корни уравнения (в зависимости от дискриминанта).

Коэффициенты могут быть заданы параметрами командной строки. Если они не заданы, то вводятся с клавиатуры. Если коэффициент введён или задан в командной строке некорректно, значение игнорируется и коэффициент вводится повторно, пока не будет введён корректно. Корректный коэффициент — значение, которое без ошибок преобразуется в действительное число.

## Метод решения

Заменой t = x² уравнение сводится к квадратному A·t² + B·t + C = 0 с дискриминантом D = B² − 4·A·C. При D < 0 действительных корней нет. Иначе находятся t₁, t₂ = (−B ± √D) / (2·A); каждое t > 0 даёт два корня x = ±√t, t = 0 даёт корень x = 0, t < 0 действительных корней не даёт.

## Программа на Python (процедурная парадигма)

### Текст программы

`lab1.py`

```python
import sys
import math


def get_coef(index, name):
    
    try:
        coef_str = sys.argv[index]
        coef = float(coef_str)
        return coef
    except:
        pass

   
    while True:
        coef_str = input("Введите коэффициент " + name + ": ")
        try:
            coef = float(coef_str)
            return coef
        except:
            print("Ошибка ввода, попробуйте еще раз")


def main():
    a = get_coef(1, "A")
    b = get_coef(2, "B")
    c = get_coef(3, "C")

    
    D = b * b - 4 * a * c
    print("Дискриминант D =", D)

    if D < 0:
        print("Действительных корней нет")
        return

    if D == 0:
        t1 = -b / (2 * a)
        t2 = t1
    else:
        t1 = (-b + math.sqrt(D)) / (2 * a)
        t2 = (-b - math.sqrt(D)) / (2 * a)

    roots = []

    if t1 >= 0:
        x1 = math.sqrt(t1)
        roots.append(x1)
        if x1 != 0:
            roots.append(-x1)

    if t2 >= 0 and t2 != t1:
        x2 = math.sqrt(t2)
        roots.append(x2)
        if x2 != 0:
            roots.append(-x2)

    if len(roots) == 0:
        print("Действительных корней нет")
    else:
        print("Корни уравнения:", roots)


main()
```

### Экранные формы

```console
$ python3 lab1.py 1 -5 4
Дискриминант D = 9.0
Корни уравнения: [2.0, -2.0, 1.0, -1.0]

$ python3 lab1.py 1 -4 0
Дискриминант D = 16.0
Корни уравнения: [2.0, -2.0, 0.0]

$ python3 lab1.py 1 1 1
Дискриминант D = -3.0
Действительных корней нет

$ python3 lab1.py abc -5 4
Введите коэффициент A: 1
Дискриминант D = 9.0
Корни уравнения: [2.0, -2.0, 1.0, -1.0]

$ python3 lab1.py
Введите коэффициент A: x
Ошибка ввода, попробуйте еще раз
Введите коэффициент A: 1
Введите коэффициент B: -5
Введите коэффициент C: 4
Дискриминант D = 9.0
Корни уравнения: [2.0, -2.0, 1.0, -1.0]
```

## Программа на C++ (ООП)

### Текст программы

`lab1.cpp`

```cpp
#include <iostream>
#include <sstream>
#include <string>
#include <limits>
#include <cmath>
#include <cstdlib>
using namespace std;
 
class Equation {
public:
    double p, q, r;
 
    Equation(double p, double q, double r) {
        this->p = p;
        this->q = q;
        this->r = r;
    }
 
    void solve() {
        double disc = q * q - 4 * p * r;
        cout << "Дискриминант: " << disc << endl;
        if (disc < 0) {
            cout << "Нет корней" << endl;
            return;
        }
        double root1 = (-q + sqrt(disc)) / (2 * p);
        double root2 = (-q - sqrt(disc)) / (2 * p);
 
        int count = 0;
        if (root1 > 0) count += 2;
        else if (root1 == 0) count += 1;
        if (disc > 0) {
            if (root2 > 0) count += 2;
            else if (root2 == 0) count += 1;
        }
 
        if (count == 0) {
            cout << "Нет корней" << endl;
            return;
        }
        if (root1 >= 0) {
            cout << "x = " << sqrt(root1);
            if (root1 > 0) cout << " " << -sqrt(root1);
            cout << endl;
        }
        if (root2 >= 0 && disc > 0) {
            cout << "x = " << sqrt(root2);
            if (root2 > 0) cout << " " << -sqrt(root2);
            cout << endl;
        }
        cout << "Найдено корней: " << count << endl;
    }
};
 
double readCoef(int argc, char* argv[], int index, string name, bool forbidZero = false) {
    if (argc > index) {
        stringstream ss(argv[index]);
        double value;
        if (ss >> value) {
            if (forbidZero && value == 0) {
                cout << "Коэффициент " << name << " не может быть равен 0 " << endl;
            } else {
                return value;
            }
        } else {
            cout << "Некорректный параметр командной строки для " << name << endl;
        }
    }
 
    double value;
    while (true) {
        cout << name << " = ";
        cin >> value;
        if (cin.eof()) {
            cout << "Ввод прерван  программа завершена." << endl;
            exit(1);
        } else if (cin.fail()) {
            cout << "Ошибка ввода, значение должно быть числом" << endl;
            cin.clear();
            cin.ignore(numeric_limits<streamsize>::max(), '\n');
        } else if (forbidZero && value == 0) {
            cout << "Коэффициент " << name << " не может быть равен 0" << endl;
        } else {
            return value;
        }
    }
}
 
int main(int argc, char* argv[]) {
    
    double coefA = readCoef(argc, argv, 1, "A", true);
    double coefB = readCoef(argc, argv, 2, "B");
    double coefC = readCoef(argc, argv, 3, "C");
    Equation eq(coefA, coefB, coefC);
    eq.solve();
    return 0;
}
 
```

Компиляция: `g++ -std=c++17 -o lab1 lab1.cpp`

### Экранные формы

```console
$ ./lab1 1 -5 4
Дискриминант: 9
x = 2 -2
x = 1 -1
Найдено корней: 4

$ ./lab1 1 -4 0
Дискриминант: 16
x = 2 -2
x = 0
Найдено корней: 3

$ ./lab1 1 1 1
Дискриминант: -3
Нет корней

$ ./lab1 abc -5 4
Некорректный параметр командной строки для A
A = 1
Дискриминант: 9
x = 2 -2
x = 1 -1
Найдено корней: 4

$ ./lab1
A = x
Ошибка ввода, значение должно быть числом
A = 1
B = -5
C = 4
Дискриминант: 9
x = 2 -2
x = 1 -1
Найдено корней: 4
```

## Вывод

В ходе работы изучены основные конструкции языка Python: функции, условные операторы, циклы, обработка исключений (`try/except`), работа с параметрами командной строки через `sys.argv` и ввод с клавиатуры. Задача решения биквадратного уравнения реализована в процедурной парадигме на Python и в объектно-ориентированной парадигме на C++ (класс `Equation`).
