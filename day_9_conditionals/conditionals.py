
def main() -> None:
    a = 3
    if a < 0:
        print('A is a negative number')
    elif a == 0:
        print('A is zero')
    else:
        print('A is a positive number')

    # Short Hand
    # code if condition else code
    b = 3
    print('A is positive') if b > 0 else print('A is negative')  # first condition met, 'A is positive' will be printed

    # logical operator
    a = 0
    if a > 0 and a % 2 == 0:
        print('A is an even and positive integer')
    elif a > 0 and a % 2 != 0:
        print('A is a positive integer')
    elif a == 0:
        print('A is zero')
    else:
        print('A is negative')

    user = 'James'
    access_level = 3
    if user == 'admin' or access_level >= 4:
        print('Access granted!')
    else:
        print('Access denied!')


main()
