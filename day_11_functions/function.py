

def main() -> None:
    # All is almost same as in javascript except
    # Dictionary unpacking
    # Define a function that takes two arguments: 'name' and 'location'
    def greet(name, location):
        # Print a greeting message using the provided arguments
        print("Hi there", name, "how is the weather in", location)

    # Call the function using keyword arguments
    greet(name="Alice", location="New York")
    # Output: Hi there Alice how is the weather in New York

    # Create a dictionary with keys matching the function's parameter names
    my_dict = {"name": "Alice", "location": "New York"}

    # Call the function using dictionary unpacking
    greet(**my_dict)
    # The ** operator unpacks the dictionary, passing its key-value pairs
    # as keyword arguments to the function.
    # Output: Hi there Alice how is the weather in New York

    # You can also define a function to accept an arbitrary number of named arguments.
    def arbitrary_named_args(**args):
        print("I received an arbitrary number of arguments, totaling", len(args))
        print("They are provided as a dictionary in my function:", type(args))
        print("Let's print them:")
        for k, v in args.items():
            print(" * key:", k, "value:", v)

    # assign default values same as in javascript
    def test_func(name = 'oleh'):
        print("Hello", name)

    test_func()
    test_func('petro')


main()








