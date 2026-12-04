# Exception Handling

# Python uses try and except to handle errors gracefully.

# try:
#     code in this block if things go well
# except:
#     code in this block run if things go wrong


try:
    print(10 + '5') # you cannot add string to a number -> lead to exception
except:
    print('Something went wrong') # this will be printed


# try:
#     name = input('Enter your name:')
#     year_born = input('Year you were born:')
#     # age = 2026 - year_born # lead to exception
#     age = 2026 - int(year_born) # lead to exception
#     print(f'You are {name}. And your age is {age}.')
# except TypeError:
#     print('Type error occured')
# except ValueError:
#     print('Value error occured')
# except ZeroDivisionError:
#     print('zero division error occured')
# else:
#     print('I usually run with the try block')
# finally:
#     print('I always run.')

# Shorten version
# try:
#     name = input('Enter your name:')
#     year_born = input('Year you born:')
#     age = 2019 - int(year_born)
    # age = 2019 - year_born
    # print(f'You are {name}. And your age is {age}.')
# Exception — який тип помилок ловити. Це базовий клас майже всіх помилок, тож ловиться все підряд.
# as e — зберегти об'єкт помилки в змінну e, щоб вивести або проаналізувати її.
# except Exception as e:
#     print('Error has accured: ', e)
# Порівняй з конкретним:
# except ValueError:          # ловить тільки ValueError
# except Exception as e:      # ловить усе і дає доступ до тексту помилки: e

