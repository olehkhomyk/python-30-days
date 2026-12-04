# Create a function returning a dictionary, where keys stand for starting letters of
# countries and values are the number of country names starting with that letter.
from functools import reduce
from typing import Any

countries = ['United Kingdom', 'United States', 'Poland', 'Ukraine', 'Germany', 'France', 'Italy',
             'Spain', 'Portugal', 'Netherlands', 'Belgium', 'Sweden', 'Norway', 'Finland', 'Denmark',
             'Iceland', 'Ireland', 'Austria', 'Switzerland', 'Czech Republic', 'Slovakia', 'Hungary',
             'Romania', 'Bulgaria', 'Greece', 'Croatia', 'Lithuania', 'Latvia', 'Estonia', 'Moldova',
             'Georgia', 'Turkey', 'Canada', 'Mexico', 'Brazil', 'Argentina', 'Chile', 'Japan', 'China',
             'India', 'South Korea', 'Australia', 'New Zealand', 'Egypt', 'South Africa', 'Kenya', ]

def group_by_first_letter(items):
    def group_items(acc: dict[str, Any], item: str):
        start_letter = item[0]

        if start_letter not in acc:
            acc[start_letter] = 0

        acc[start_letter] += 1

        return acc
    return reduce(group_items, items, {})


print(group_by_first_letter(countries))
