# Python PIP - Python Package Manager
# Same as npm for the JavaScript

# Commands
# pip --version
# pip 26.0.1
# (python 3.9)

# To install something with pip we use:
# pip install <package name>

# pip install numpy
# NumPy is the fundamental package for scientific computing with Python. It contains among other things:
# a powerful N-dimensional array object
# sophisticated (broadcasting) functions
# tools for integrating C/C++ and Fortran code
# useful linear algebra, Fourier transform, and random number capabilities

import numpy


print('NumPy version: ', numpy.version.version)

lst = [1, 2, 3, 4, 5]

np_arr = numpy.array(lst)

print(np_arr)
print(np_arr.min())
print(np_arr.max())
print(np_arr.mean())
print(np_arr + 2)
print(np_arr * 3)

# pip install pandas
# Pandas is an open source, BSD-licensed library providing high-performance,
# easy-to-use data structures and data analysis tools for the Python programming language.
# Let us install the big brother of numpy, pandas:

import pandas as pd

df = pd.DataFrame({
    'first_name': ['Oleh', 'John', 'Lyuba'],
    'country': ['Germany', 'USA', 'UK'],
    'score': [350, 400, 150]
})

print(df)

import webbrowser

url_lists = [
    'http://www.python.org',
    'https://www.linkedin.com/in/asabeneh/',
    'https://github.com/Asabeneh',
    'https://twitter.com/Asabeneh',
]

# opens the above list of websites in a different tab
# for url in url_lists:
#     webbrowser.open_new_tab(url)

# Uninstalling Packages
# If you do not like to keep the installed packages, you can remove them using the following command.
# pip uninstall packagename

# List of Packages
# To see the installed packages on our machine. We can use pip followed by list.
# pip list

# PIP Freeze
# Generate installed Python packages with their version
# and the output is suitable to use it in a requirements file.
# A requirements.txt file is a file that should contain
# all the installed Python packages in a Python project.

# Command to save packages:
# pip freeze > requirements.txt


import requests



url = 'https://restcountries.eu/rest/v2/all'  # countries api
response = requests.get(url)  # opening a network and fetching a data
print(response) # response object
print(response.status_code)  # status code, success:200
countries = response.json()
print(countries[:1])  # we sliced only the first country, remove the slicing to see all countries


# Creating a Package




