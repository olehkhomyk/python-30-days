
def main() -> None:
    # Set we use for the uniq items
    # Creating a Set
    st = set()

    # syntax
    st1 = {'item1', 'item2', 'item3', 'item4'}

    print(st)
    print(st1)

    # Add one item using add() only one item can be added with .add()
    st3 = {'item1', 'item2', 'item3', 'item4'}
    st3.add('item5')
    print(st3)

    # Add multiple items using update() The update() allows to add multiple items to a set.
    # The update() takes a list argument.
    st3 = {'item1', 'item2', 'item3', 'item4'}
    st3.update(['item5', 'item6', 'item7'])
    print(st3)

    # Removing Items from a Set
    st3.remove('item2')
    print(st3)

    # If we want to clear or empty the set we use clear method.
    st3.clear()
    print(st3)

    # syntax
    lst = ['item1', 'item2', 'item3', 'item4', 'item1']
    st4 = set(lst)  # {'item2', 'item4', 'item1', 'item3'} - the order is random, because sets in general are unordered
    print(st4)

    # Joining Sets
    # syntax
    st1 = {'item1', 'item2', 'item3', 'item4'}
    st2 = {'item5', 'item6', 'item7', 'item8'}
    st3 = st1.union(st2)  # st3 = st1 | st2 - returns a new set
    print(st3)

    # Finding Intersection Items
    # syntax
    st1 = {'item1', 'item2', 'item3', 'item4'}
    st2 = {'item3', 'item2'}
    st1.intersection(st2)  # {'item3', 'item2'}
    # or using thia : st1 & st2
    print(st1 & st2)

    a = {1, 2}
    b = {1, 2, 3}
    a.issubset(b)  # True: усі елементи a є в b
    b.issuperset(a)  # True: b містить усі елементи a

    # Checking the Difference Between Two Sets
    # syntax
    st1 = {'item1', 'item2', 'item3', 'item4'}
    st2 = {'item2', 'item3'}
    st2.difference(st1)  # set() : st2 - st1
    st1.difference(st2)  # {'item1', 'item4'} => st1\st2  : st2 - st1
    

main()
