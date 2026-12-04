
def main() -> None:
    dict1 = {
        "name": "oleh",
        "sname": "khomyk"
    }
    print(dict1)

    # Dictionary Length
    dct = {'key1': 'value1', 'key2': 'value2', 'key3': 'value3', 'key4': 'value4'}
    print(len(dct))  # 4

    # Accessing Dictionary Items
    # syntax
    dct = {'key1': 'value1', 'key2': 'value2', 'key3': 'value3', 'key4': 'value4'}
    print(dct['key1'])  # value1
    print(dct['key4'])  # value4

    # Accessing an item by key name raises an error if the key does not exist.
    # To avoid this error first we have to check if a key exist or we can use the get method.
    # The get method returns None, which is a NoneType object data type, if the key does not exist.
    print(dct.get('key3'))
    # throw error, as n check and no item exists
    # print(dct['key7'])
    # None if not exists
    print(dct.get('key7'))

    # We can add new key and value pairs to a dictionary
    # syntax
    dct5 = {'key1': 'value1', 'key2': 'value2', 'key3': 'value3', 'key4': 'value4'}
    dct5['key5'] = 'value5'
    print(dct5)

    # check item exists in dict
    print('key2' in dct5)  # True
    print('key7' in dct5)  # False

    # pop(key): removes the item with the specified key name:
    # popitem(): removes the last item
    # del: removes an item with specified key name
    dct = {'key1': 'value1', 'key2': 'value2', 'key3': 'value3', 'key4': 'value4'}
    dct.pop('key1')  # removes key1 item
    dct = {'key1': 'value1', 'key2': 'value2', 'key3': 'value3', 'key4': 'value4'}
    dct.popitem()  # removes the last item
    del dct['key2']  # removes key2 item

    # Changing Dictionary to a List of Items
    # syntax
    dct = {'key1': 'value1', 'key2': 'value2', 'key3': 'value3', 'key4': 'value4'}
    print(dct.items())  # dict_items([('key1', 'value1'), ('key2', 'value2'), ('key3', 'value3'), ('key4', 'value4')])

    # Clearing a Dictionary
    # syntax
    dct = {'key1': 'value1', 'key2': 'value2', 'key3': 'value3', 'key4': 'value4'}
    print(dct.clear())  # None

    # Copy a Dictionary
    dct8 = {'key1': 'value1', 'key2': 'value2', 'key3': 'value3', 'key4': 'value4'}
    dct_copy = dct8.copy()  # {'key1':'value1', 'key2':'value2', 'key3':'value3', 'key4':'value4'}
    print(dct_copy)

    # Getting Dictionary Keys as a List
    # syntax
    dct = {'key1': 'value1', 'key2': 'value2', 'key3': 'value3', 'key4': 'value4'}
    keys = dct.keys()
    print(keys)  # dict_keys(['key1', 'key2', 'key3', 'key4'])

    # Getting Dictionary Values as a List
    # syntax
    dct = {'key1': 'value1', 'key2': 'value2', 'key3': 'value3', 'key4': 'value4'}
    values = dct.values()
    print(values)  # dict_values(['value1', 'value2', 'value3', 'value4'])

    # Для звичайного списку:
    keys = list(dct.keys())
    values = list(dct.values())

    print(keys)  # ['key1', 'key2', 'key3', 'key4']
    print(values) 

main()