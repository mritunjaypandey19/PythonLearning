from pickle import GLOBAL

a = 100  # Global variable


def func():
    b = 200  # Local variable
    print(a)
    print(b)


func()

x = 500


def funcG():
    global x
    print(x)
    
funcG()
