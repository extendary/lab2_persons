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
