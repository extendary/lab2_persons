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
