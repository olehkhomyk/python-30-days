






# A tuple is a collection of different data types which
# is ordered and unchangeable (immutable)
# Methods
# tuple(): to create an empty tuple
# count(): to count the number of a specified item in a tuple
# index(): to find the index of a specified item in a tuple
def main() -> None:
    # Ways to create tuple
    tpl1 = tuple()
    items = ('first', 'second', 'third')

    print(len(items)) # 3

    second_item = items[1] # Access by index, same as list
    print(second_item) # second

    # Negative indexing Negative indexing means beginning from the end, -1 refers to the last item,
    # -2 refers to the second last and the negative of the list/tuple length refers to the first item.
    last_item = items[-1]
    print(last_item) # third

    # Slicing - we can slice out a sub-tuple by specifying a range of indexes where to start and where to end
    tpl = ('item1', 'item2', 'item3', 'item4')
    all_items = tpl[0:4]  # all items
    all_items = tpl[0:]  # all items
    middle_two_items = tpl[1:3]  # does not include item at index 3

    print(middle_two_items) # ('item2', 'item3')

    # Negative indexes range
    all_items = tpl[-4:]  # all items
    middle_two_items = tpl[-3:-1]  # does not include item at index 3 (-1). ('item2', 'item3')

    print(middle_two_items) #

    # Tuple to list:
    fruits = ('banana', 'orange', 'mango', 'lemon')
    fruits = list(fruits)
    fruits[0] = 'apple'
    print(fruits)  # ['apple', 'orange', 'mango', 'lemon']
    fruits = tuple(fruits)
    print(fruits)  # ('apple', 'orange', 'mango', 'lemon')

    # Checking an Item in a Tuple
    fruits = ('banana', 'orange', 'mango', 'lemon')
    print('orange' in fruits)  # True
    print('apple' in fruits)  # False
    # fruits[0] = 'apple'  # TypeError: 'tuple' object does not support item assignment

    # Joining Tuples
    tpl1 = ('item1', 'item2', 'item3')
    tpl2 = ('item4', 'item5', 'item6')
    tpl3 = tpl1 + tpl2
    print(tpl3)

    # Deleting Tuples
    tpl5 = ('item1', 'item2', 'item3')
    del tpl5


main()

