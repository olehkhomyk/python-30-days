

def main() -> None:
    greeting = "Hello"
    greetings = ["Hello", "Hey", "Howdy"]
    greetings_uniq = {"Hello", "Hey", "Howdy"}

    # Build in functions
    print(greeting)
    print(len(greeting)) # length -> 5
    print(len(greetings))  # length -> 3
    print(len(greetings_uniq))  # length -> 3

    print(int('25')) # to number -> 25
    # print(int('22h')) # to number -> throw error
    print(float('19'))  # to float number -> 19.0

    # username = input('What is your name?') # stdin -> waiting you to type name into terminal and press enter.
    # print(username)

    print(help('keywords')) # Print the Python reserved words: False, break, for, not...

    print(min([23,32,11,11,1,2,3,-5,26])) # Min from list
    print(max([23,32,11,11,1,2,3,-5,26])) # Max from list
    print(sum([23,32,11,11,1,2,3,-5,26])) # Sum of the list

    # float to int
    gravity = 9.81
    print(int(gravity))  # 9 (round to smaller)

    num_str = '10.6'
    num_float = float(num_str)  # Convert the string to a float first
    num_int = int(num_float)  # Then convert the float to an integer, otherwise error.

    print('Num int: ', num_int)

    fullname = 'Superhero'
    print(list(fullname)) # sting to list -> ['S', 'u', 'p', 'e', 'r', 'h', 'e', 'r', 'o']






main()
