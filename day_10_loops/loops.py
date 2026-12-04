
def main() -> None:
    # While
    count = 0
    while count < 5:
        print(count)
        count = count + 1
    # prints from 0 to 4

    # While + else
    count = 0
    while count < 5:
        print(count)
        count = count + 1
    else:
        print(count) # print - 5, while it already passed

    # break and continue same as in javascript
    count = 0
    while count < 5:
        if count == 3:
            count += 1
            continue
        print(count)
        count = count + 1

    # For Loop
    numbers = [0, 1, 2, 3, 4, 5]
    for number in numbers:  # number is temporary name to refer to the list's items, valid only inside this loop
        print(number)  # the numbers will be printed line by line, from 0 to 5

    # for trough string
    language = 'Python'
    for letter in language:
        print(letter)

    for i in range(len(language)):
        print(language[i])

    # tuple
    numbers = (0, 1, 2, 3, 4, 5)
    for number in numbers:
        print(number)

    # dictionary
    person = {
        'first_name': 'Asabeneh',
        'last_name': 'Yetayeh',
        'age': 250,
        'country': 'Finland',
        'is_marred': True,
        'skills': ['JavaScript', 'React', 'Node', 'MongoDB', 'Python'],
        'address': {
            'street': 'Space street',
            'zipcode': '02210'
        }
    }
    for key in person:
        print(key)

    for key, value in person.items():
        print(key, value)  # this way we get both keys and values printed out

    # Using For Loop in set
    it_companies = {'Facebook', 'Google', 'Microsoft', 'Apple', 'IBM', 'Oracle', 'Amazon'}
    for company in it_companies:
        print(company)

    # The Range Function
    # The range() function is used to return a list of numbers.
    # The range(start, end, step) takes three parameters: starting, ending and increment.
    # By default it starts from 0 and the increment is 1.
    # The range sequence needs at least 1 argument (end). Creating sequences using range
    lst = list(range(11))
    print(lst)  # [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    st = set(range(1, 11))  # 2 arguments indicate start and end of the sequence, step set to default 1
    print(st)  # {1, 2, 3, 4, 5, 6, 7, 8, 9, 10}

    lst = list(range(0, 11, 2))
    print(lst)  # [0, 2, 4, 6, 8, 10]
    st = set(range(0, 11, 2))
    print(st)  # {0, 2, 4, 6, 8, 10}

    # for backward from start to end
    lst = list(range(11, 0, -2))
    print(lst)  # [11,9,7,5,3,1]

    for number in range(11):
        print(number)  # prints 0 to 10, not including 11


main()








