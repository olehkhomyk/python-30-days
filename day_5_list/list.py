









def main() -> None:
    # ways to create List.
    # 1 way - using function
    products = list() # Empty list
    print(len(products)) # 0

    # 2 way - using square brackets
    tags = []
    print(len(tags)) # 0

    # Lists can have items of different data types
    some_list = ['Asabeneh', 250, True, {'country': 'Finland', 'city': 'Helsinki'}, False]
    # Access by index 0...n
    print(some_list[1]) #  250
    # Accessing List Items Using Negative Indexing
    # Negative indexing means beginning from the end, -1 refers to the last item, -2 refers to the second last item.
    print(some_list[-1]) #  False

    # List distruct/unpack
    items = ['item1', 'item2', 'item3', 'item4', 'item5', 'item6', 'item7', 'item8', 'item9']
    # just simply with coma, and rest - using asterix *rest
    # also after rest one more can be used to get last_item
    first_item, second_item, third_item, *rest, last_item = items

    print(first_item) # item1
    print(second_item) # item2
    print(third_item) # item3
    print(rest) # ['item4', 'item5', 'item6', 'item7', 'item8']
    print(last_item) # item9

    # Slicing the list. Returns new instance
    sliced_list = items[0:]
    print('items[0:]', sliced_list) # ['item1', 'item2', 'item3', 'item4', 'item5', 'item6', 'item7', 'item8', 'item9']
    print('items[0:3]', sliced_list[0:3]) # ['item1', 'item2', 'item3']
    # here we used a 3rd argument, step. It will take every 2cnd item
    print('items[::2]', sliced_list[::2]) # ['item1', 'item3', 'item5', 'item7', 'item9']

    # shallow copy, as in javascript, just copy parent array instance
    list_copy_1 = items[:]
    list_copy_1[len(list_copy_1) - 1] = 'item_last' # changed last element in list.
    print(list_copy_1) # ['item1', 'item2', ...'item_last']

    # Adding Items to a List
    list_copy_2 = items[:2]
    list_copy_2.append('third_item')
    print(list_copy_2) # ['item1', 'item2', 'third_item']

    # Inserting Items into a List.
    # Note that other items are shifted to the right.
    list_copy_2.insert(2, 'after_second_item')
    print(list_copy_2)  # ['item1', 'item2', 'after_second_item', 'third_item']

    # Removing Items from a List. not by index but by item match
    list_copy_2.remove('item1')
    print(list_copy_2) # ['item2', 'after_second_item', 'third_item']
    # Removing Items Using Del
    del list_copy_2[0]
    print(list_copy_2)  # ['after_second_item', 'third_item']

    # Clearing List Items
    list_copy_2.clear()
    print(list_copy_2) # []

    # Copy list
    list_copy_3 = items.copy() # same as items[:]
    print(list_copy_3) # ['item1', 'item2', 'item3', 'item4', 'item5', 'item6', 'item7', 'item8', 'item9']

    # Joining Lists (+)
    positive_numbers = [1, 2, 3, 4, 5]
    zero = [0]
    negative_numbers = [-5, -4, -3, -2, -1]
    integers = negative_numbers + zero + positive_numbers
    print(integers)  # [-5, -4, -3, -2, -1, 0, 1, 2, 3, 4, 5]

    # join using .extend() | mutate the list on which extend was called
    list1 = ['item1', 'item2']
    list2 = ['item3', 'item4', 'item5']
    list1.extend(list2)
    print(list1)  # ['item1', 'item2', 'item3', 'item4', 'item5']

    # Counting Items in a List
    ages = [22, 19, 24, 25, 26, 24, 25, 24]
    print(ages.count(24)) # 3

    # Finding Index of an Item
    ages = [22, 19, 24, 25, 26, 24, 25, 24]
    print(ages.index(24))  # 2, the first occurrence

    # Reversing the list
    fruits = ['banana', 'orange', 'mango', 'lemon']
    fruits.reverse()
    print(fruits) # ['lemon', 'mango', 'orange', 'banana']

    # Sorting the list
    fruits.sort()
    print(fruits)  # sorted in alphabetical order, ['banana', 'lemon', 'mango', 'orange']
    fruits.sort(reverse=True)
    print(fruits)  # ['orange', 'mango', 'lemon', 'banana']










main()
