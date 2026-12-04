# Using python os module it is possible to automatically perform many operating system tasks.
# The OS module in Python provides functions for creating, changing current working directory,
# and removing a directory (folder), fetching its contents,
# changing and identifying the current directory.

# import the module
import os
import shutil
from threading import Timer

DIR_NAME = 'test_dir'

# Log the current directory
os.listdir('.')

is_folder_exists = os.path.isdir(DIR_NAME)

if is_folder_exists:
    # Removing directory
    os.rmdir('./{}'.format(DIR_NAME))

# Creating a directory
os.mkdir(DIR_NAME)
print('Directory {} created'.format(DIR_NAME))

# Changing the current directory
os.chdir(DIR_NAME)
print('Directory {} opened'.format(DIR_NAME))

# Getting current working directory
curr_path = os.getcwd()
print('Path for the directory: {}'.format(curr_path))

os.chdir('../')

# Log the current directory
os.listdir('.')

def remove_folder(name: str) -> None:
    if os.path.isdir(DIR_NAME):
        os.rmdir(name)
        print('Directory {} successfully removed'.format(DIR_NAME))
    else:
        print('No such directory found'.format(DIR_NAME))


Timer(10, lambda: remove_folder(DIR_NAME)).start()

