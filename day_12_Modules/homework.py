from enum import Enum
from math import radians
from string import digits, ascii_letters
from random import choice, randint, shuffle
from sys import argv
from typing import Any
from time import perf_counter

symbols = ascii_letters + digits

# HOMEWORK

# ------------- 1 TASK -------------
def random_str_gen(size: int):
    random_id = ''

    for _ in range(size):
         random_id += str(symbols[randint(0, len(symbols) - 1)])

    return random_id

def random_str_gen_v2(size: int):
    return ''.join(choice(symbols) for _ in range(size))

second_arg, third_arg = (argv[1:] + [None, None])[:2]

if second_arg and third_arg:
    for _ in range(int(second_arg)):
        # user_id = random_str_gen(int(argv[2]))
        user_id = random_str_gen_v2(int(third_arg))
        print(user_id)


# ------------- 2 TASK -------------
class ColorType(Enum):
    HEX = 'HEX'
    RGB = 'RGB'

def hex_color_gen():
    return '#{}'.format(random_str_gen(6).lower())

def rgb_color_gen():
    return 'rgb({},{},{})'.format(randint(0, 255), randint(0, 255), randint(0, 255))


def generate_colors(type: ColorType, quantity: int) -> list[str]:
    colors = []

    for item in range(quantity):
        if type == ColorType.HEX:
            colors.append(hex_color_gen())
        elif type == ColorType.RGB:
            colors.append(rgb_color_gen())

    return colors

# print(generate_colors(ColorType.HEX, 3))
# print(generate_colors(ColorType.RGB, 2))
# print(generate_colors(ColorType.RGB, 5))
# print(generate_colors(ColorType.HEX, 5))


# ------------- 3 TASK -------------

# shuffle_value = list(range(100_000))

# 466.232 ms
# def shuffle_list(items: list[Any]) -> list[Any]:
#     new_list = []
#     random_indexes = set()
#     items_length = len(items)
#
#     while len(random_indexes) < items_length:
#         random_index = randint(0, items_length - 1)
#         if random_index not in random_indexes:
#             new_list.append(items[random_index])
#             random_indexes.add(random_index)
#
#     return new_list

# 54.148 ms
def shuffle_list(items: list[Any]) -> list[Any]:
    copy = items.copy()
    new_items = []

    while len(copy) > 0:
        last_item_index = len(copy) - 1
        random_index = randint(0, last_item_index)
        # Important, as if we remove item from the middle of the array it shifts the whole items
        # which lead to heavy operation, just swap it with last item and then remove from end.
        copy[last_item_index], copy[random_index] = copy[random_index], copy[last_item_index]
        new_items.append(copy.pop())

    return new_items

# shuffle_value = list(range(100_000))
# start = perf_counter()

# shuffled_list = shuffle_list(shuffle_value)

# print(f"{(perf_counter() - start) * 1000:.3f} ms")


def unique_random_ints() -> list[int]:
    return shuffle_list(list(range(9)))


print(unique_random_ints())

