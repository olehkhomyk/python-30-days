


# Flatten the following list to a new list:


countries = [[('Finland', 'Helsinki')], [('Sweden', 'Stockholm')], [('Norway', 'Oslo')]]

def flat_countries(countries):
    return [[country[0][0], country[0][1]] for country in countries]

print(flat_countries(countries))


def map_countries(countries: list[tuple[str, str]]) -> list[dict[str, str]]:
    return [{ 'country': country[0][0], 'city': country[0][1] } for country in countries]

print(map_countries(countries))

names = [[('Asabeneh', 'Yetayeh')], [('David', 'Smith')], [('Donald', 'Trump')], [('Bill', 'Gates')]]

def map_to_fullname(countries: list[tuple[str, str]]) -> list[str]:
    return [country[0][0] + ' ' + country[0][1] for country in countries]

print(map_to_fullname(names))
