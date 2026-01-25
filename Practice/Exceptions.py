#ZeroDivisionError: Occurs when attempting to divide a number by zero.

try:
    result = 10 / 0
except ZeroDivisionError:
    print("Cannot divide by zero!")
        
        
#TypeError: Occurs when an operation or function is applied to an object of an inappropriate type.

try:
    result = "hello" + 5
except TypeError:
    print("Cannot concatenate string and integer.")
    
#NameError: Occurs when a local or global name is not found.

try:
    print(undefined_variable)
except NameError:
    print("Variable 'undefined_variable' is not defined.")
    
#FileNotFoundError: Occurs when a file or directory is requested but does not exist.

try:
    with open("non_existent_file.txt", "r") as f:
        content = f.read()
except FileNotFoundError:
    print("The specified file was not found.")
    
#IndexError: Occurs when a sequence subscript (index) is out of range.

my_list = [1, 2, 3]
try:
   print(my_list[5])
except IndexError:
    print("Index out of range.")
    
#ValueError: Occurs when a built-in operation or function receives an argument that has the right type but an inappropriate value.

try:
    num = int("abc")
except ValueError:
    print("Cannot convert 'abc' to an integer.")