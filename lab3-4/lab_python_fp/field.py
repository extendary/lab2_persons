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
