# File Handling


# with open('test.txt','w') as f:
#     f.write('This text will be written in a newly created file')

# In Python to handle data we use open() built-in function.
# open('filename', mode) # mode(r, a, w, x, t,b)  could be to read, write, update

# “r” - Read - Default value. Opens a file for reading, it returns an error if the file does not exist
# “a” - Append - Opens a file for appending, creates the file if it does not exist
# “w” - Write - Opens a file for writing, creates the file if it does not exist
# “x” - Create - Creates the specified file, returns an error if the file exists
# “t” - Text - Default value. Text mode
# “b” - Binary - Binary mode (e.g. images)

file_data = open('test.txt')
print(file_data) # <_io.TextIOWrapper name='test.txt' mode='r' encoding='UTF-8'>

# Opened file has different reading methods: read(), readline, readlines.
# An opened file has to be closed with close() method.

txt = file_data.read()
# перший read() прочитав весь файл, і курсор файлу став у кінець.
# Другий read(10) почав читати з кінця, а там уже нічого немає, тому повернувся порожній рядок ''.
txt_10_chars = file_data.read(10)
print(type(txt))
print('Full: ', txt)
print('10: ', txt_10_chars)
# File must be closed after use.
file_data.close()


file_data2 = open('test.txt')
# Read from the 0 to 10
txt_ten_chars = file_data2.read(10)
# Read from the 10 to 20, as first 10 has already been red
txt_next_ten_chars = file_data2.read(10)
print('first ten chars', txt_ten_chars)
print('second ten chars', txt_next_ten_chars)
file_data2.close()

# Read lines
file_data = open('test.txt')
lines = file_data.readlines()
print(type(lines)) # <class 'list'>
print(lines) # ['hello my friend', 'I am text file, an...]
file_data.close()

# another way to read lines:
file_data = open('test.txt')
lines = file_data.read().splitlines()
print(type(lines)) # <class 'list'>
print(lines) # ['hello my friend', 'I am text file, an...]
file_data.close()


# After we open a file, we should close it.
# There is a high tendency of forgetting to close them.
# There is a new way of opening files using with - closes the files by itself.
# Let us rewrite the the previous example with the with method:
# With will close the file automatically, as it already ahs registered __exit__ as close file.
with open('test.txt') as f:
    lines = f.read().splitlines()
    print(type(lines))
    print(lines)

# Opening Files for Writing and Updating
# To write to an existing file, we must add a mode as parameter to the open() function:
# “a” - append - will append to the end of the file, if the file does not exist it creates a new file.
# “w” - write - will overwrite any existing content, if the file does not exist it creates.
# "a+" - write append and read
# "w+" - write and read
# with open('test.txt','a') as f:
#     f.write('\n This text has to be appended at the end')
    # print(f.read())

# with open('test.txt','w') as f:
#     f.write('This text will be written in a newly created file')

with open('test.txt') as f:
    print(f.read())

# Remove the file
import os
# os.remove('test2.txt')
# If the file does not exist, the remove method will raise an error,
# so it is good to use a condition like this:
if os.path.exists('test2.txt'):
    os.remove('test2.txt')
else:
    print('The file does not exist')

# File with json Extension
# JSON stands for JavaScript Object Notation. Actually, it is a stringified JavaScript object or Python dictionary.
# dictionary
person_dct= {
    "name":"Asabeneh",
    "country":"Finland",
    "city":"Helsinki",
    "skills":["JavaScrip", "React","Python"]
}
# JSON: A string form a dictionary
person_json = "{'name': 'Asabeneh', 'country': 'Finland', 'city': 'Helsinki', 'skills': ['JavaScrip', 'React', 'Python']}"

# we use three quotes and make it multiple line to make it more readable
person_json = '''{
    "name":"Asabeneh",
    "country":"Finland",
    "city":"Helsinki",
    "skills":["JavaScrip", "React","Python"]
}'''

# Changing JSON to Dictionary
import json
# JSON
person_json = '''{
    "name": "Asabeneh",
    "country": "Finland",
    "city": "Helsinki",
    "skills": ["JavaScrip", "React", "Python"]
}'''
# let's change JSON to dictionary
person_dct = json.loads(person_json)
print(type(person_dct))
print(person_dct)
print(person_dct['name'])

# Changing Dictionary to JSON
# python dictionary
person = {
    "name": "Asabeneh",
    "country": "Finland",
    "city": "Helsinki",
    "skills": ["JavaScrip", "React", "Python"]
}
# let's convert it to  json
person_json = json.dumps(person, indent=4) # indent could be 2, 4, 8. It beautifies the json
print(type(person_json))
print(person_json)

# Write dict to a file
with open('example.json', 'w', encoding='utf-8') as f:
    json.dump(person, f, ensure_ascii=False, indent=4)



# File with csv Extension
# CSV stands for comma separated values.
# CSV is a simple file format used to store tabular data, such as a spreadsheet or database.
# CSV is a very common data format in data science.

# It is simply lines and values comma separated
# example (first row headers usually):
# "name","country","city","skills"
# "Asabeneh","Finland","Helsinki","JavaScript"

import csv
with open('example.csv') as f:
    csv_reader = csv.reader(f, delimiter=',') # we use, reader method to read csv
    line_count = 0
    for row in csv_reader:
        if line_count == 0:
            print(f'Column names are: {", ".join(row)}')
            line_count += 1
        else:
            print(f'\t{row[0]} is a teachers. he lives in {row[1]}, {row[2]}.')
            line_count += 1
    print(f'Number of lines: {line_count}')


# File with xml Extension
# XML is another structured data format which looks like HTML. In XML the tags are not predefined.
# The first line is an XML declaration.
# The person tag is the root of the XML.
# The person has a gender attribute. Example:XML

# import xml.etree.ElementTree as ET

# tree = ET.parse('./files/xml_example.xml')
# root = tree.getroot()
# print('Root tag:', root.tag)
# print('Attribute:', root.attrib)
# for child in root:
#     print('field: ', child.tag)



