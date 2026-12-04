# Import whole module
import my_module_1

# Import separate methods from the module
from my_module_1 import test_connections

# Import and rename method from module
from my_module_1 import goodbye as local_goodbye

def main():
    print(my_module_1.greetings())
    print(test_connections())
    print(local_goodbye())

main()