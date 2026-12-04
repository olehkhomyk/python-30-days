# Classes and Objects


# Python is an object oriented programming language.
# Everything in Python is an object, with its properties and methods.
# A number, string, list, dictionary, tuple, set etc.
# used in a program is an object of a corresponding built-in class.
# We create class to create an object.
# A class is like an object constructor, or a “blueprint” for creating objects.
# We instantiate a class to create an object.
# The class defines attributes and the behavior of the object,
# while the object, on the other hand, represents the class.



# Creating a Class

class Person:
    pass # pass - we use only to be able to leave empty body of any type of scope like: function, class, loop etc...

print(Person) # logs: <class '__main__.Person'>


# Creating an Object

person = Person()

print(person) # <__main__.Person object at 0x100688bb0>

# Class Constructor

class Human:
    def __init__(self, name): # __init__ -> is constructor for the class.
        self.name = name

    def info(self):
        print(f'I am human with the name: {self.name}')

oleg = Human('Oleh')

print(oleg.name)
oleg.info()

# Inheritance


class Doctor(Human):
    def treat(self):
        print(f'I am Doctor: {self.name}, and I will treat you')

    def info(self):
        super().info()
        print('And also I am a doctor, feel free to ask questions :)')


doctor_yura = Doctor('Yura')

doctor_yura.treat()
doctor_yura.info()






