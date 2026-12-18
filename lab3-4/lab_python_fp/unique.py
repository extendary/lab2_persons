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
