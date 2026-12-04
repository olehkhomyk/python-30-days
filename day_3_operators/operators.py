


def write_number_table() -> None:
    i = 1
    while i <= 5:
        print(i, end=" ")

        for j in range(4):
            print(i ** j, end=" ")

        print()
        i += 1

# Task log this result:
# 1 1 1 1 1
# 2 1 2 4 8
# 3 1 3 9 27
# 4 1 4 16 64
# 5 1 5 25 125



def main() -> None:
    x = 10
    y = 15

    # Operators: and, or, not

    # can be simplified:
    # if y > x > 0:
    if y > x and x > 0:
        print('y greater than x and greater then 0')

    if x > 0 or y > 0:
        print('x greater than 0 and y more then 0')

    if not x == 0:
        print('x not equal to 0')

    write_number_table()


main()




