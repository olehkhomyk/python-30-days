

def main():
    first_name = 'Yellow'
    last_name = 'Boronka'
    language = 'Python'
    # the way to Interpolation string with the variables.
    formated_string = 'I am {} {}. I teach {}'.format(first_name, last_name, language)
    print(formated_string)

    # String Interpolation / f - Strings(Python 3.6 +). Use f'{variable}'
    print(f'I am {first_name} {last_name}. I teach {language}')


    radius = 10
    pi = 3.14
    area = pi * radius ** 2
    # 2 digits after decimal
    formated_string = 'The area of a circle with a radius {} is {:.2f}.'.format(radius, area)
    print(formated_string)

    # Unpacking (destruct) Characters
    language = 'Python'
    # throw error if more variables than symbols in string.
    a,b,c,d,e,f = language
    print(a,b,c,d,e,f)

    # Or also using indexes and  throw error if language[6] which is not existing
    print(language[0], language[1], language[2], language[3], language[4], language[5])

    # Also last letter can be printed using -1 as it goes to back of the list.
    last_letter = language[-1]
    print(last_letter)

    # Slice
    first_three = language[0:3]  # starts at zero index and up to 3 but not include 3
    print(first_three)  # Pyt
    last_three = language[3:6]
    print(last_three) # hon

    # Another way
    last_three = language[-3:]
    print(last_three)  # hon
    last_three = language[3:]
    print(last_three)  # hon

    # Reversing a String
    greeting = 'Hello, World!'
    print(greeting[::-1])  # !dlroW ,olleH

    challenge = 'thirty days of python'
    print(challenge.capitalize())  # 'Thirty days of python'

    # Count the number of symbols
    challenge = 'thirty days of python'
    print(challenge.count('y'))  # 3
    print(challenge.count('y', 7, 14))  # 1,   count(char_to_find, from, to)
    print(challenge.count('th'))  # 2`

    # Checks if a string ends with a specified ending
    challenge = 'thirty days of python'
    print(challenge.endswith('on'))  # True
    print(challenge.endswith('tion'))  # False

    # Returns the index of the first occurrence of a substring, if not found returns -1
    challenge = 'thirty days of python'
    print(challenge.find('y'))  # 5
    print(challenge.find('th'))  # 0

    # rfind(): Returns the index of the last occurrence of a substring, if not found returns -1
    challenge = 'thirty days of python'
    print(challenge.rfind('y'))  # 16
    print(challenge.rfind('th'))  # 17

    # Checks if all characters in a string are numbers (0-9 and some other unicode characters for numbers)
    challenge = 'Thirty'
    print(challenge.isdigit())  # False
    challenge = '30'
    print(challenge.isdigit())  # True

    # Replaces substring with a given string
    challenge = 'thirty days of python'
    print(challenge.replace('python', 'coding'))  # 'thirty days of coding'

    # Splits the string, using given string or space as a separator
    challenge = 'thirty days of python'
    print(challenge.split())  # ['thirty', 'days', 'of', 'python']
    challenge = 'thirty, days, of, python'
    print(challenge.split(', '))  # ['thirty', 'days', 'of', 'python']
    # But to split into each char array use list(str)
    print(list(challenge[0: 6])) # ['t', 'h', 'i', 'r', 't', 'y']

    # Returns a title cased string
    challenge = 'thirty days of python'
    print(challenge.title())  # Thirty Days Of Python

    # Replaces tab character with spaces, default tab size is 8. It takes tab size argument
    # \t adds a tab to a string, moving the following text to the next tab stop.
    challenge = 'thirty\tdays\tof\tpython'
    print(challenge)
    print(challenge.expandtabs())  # 'thirty  days    of      python'
    print(challenge.expandtabs(10))  # 'thirty    days      of        python'


main()

