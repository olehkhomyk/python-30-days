
# The sys module provides functions and variables used to manipulate different parts of the Python runtime environment.
# Function sys.argv returns a list of command line arguments passed to a Python script.
# The item at index 0 in this list is always the name of the script,
# at index 1 is the argument passed from the command line.

import sys

#print(sys.argv[0], argv[1],sys.argv[2])  # this line would print out: filename argument1 argument2
# After run: python sys_modules.py Oleh 30days
# print('Welcome {}. Enjoy  {} challenge!'.format(sys.argv[1], sys.argv[2]))
# Output: Welcome Oleh. Enjoy  30days challenge!

# Exit the program: 0 means success, 1 means an error.
# Example: stop if the input file is missing.
# sys.exit(1)

# Largest index/size supported by the platform.
# NOT the largest int — Python integers can be larger.
print(sys.maxsize)

# Folders where Python looks for modules when using import.
# Useful for debugging ModuleNotFoundError.
print(sys.path)

# Python version and build information.
# Useful for checking the environment and debugging.
print(sys.version)

# Lines after sys.exit(1) normally won't run.