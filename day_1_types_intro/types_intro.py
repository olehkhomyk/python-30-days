
def main() -> None:
    word = "Hello World"
    age = 12
    is_adult = False
    tabs = ['General', 'Additional Information', 'Settings']
    random_list = [11, 'Hello', False, None, 8.5]
    profile_info = {
        'first_name': 'John',
        'last_name': 'Doe',
        'is_married': True,
        'skills': ['java', 'rust', 'python'],
    }
    # Tuple is immutable. so info here must be stored as const.
    months = ('December', 'January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November')
    # Set - it is uniq values.
    identifiers = { 'sha221', 'sha223', 'sha225' }

    print(word, ' : ', type(word))
    print(age, ' : ', type(age))
    print(is_adult, ' : ', type(is_adult))
    print(tabs, ' : ', type(tabs))
    print(random_list, ' : ', type(random_list))
    print(profile_info, ' : ', type(profile_info))
    print(months, ' : ', type(months))
    print(identifiers, ' : ', type(identifiers))

main()
