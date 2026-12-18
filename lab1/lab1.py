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
