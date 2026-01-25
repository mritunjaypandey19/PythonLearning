# Ex 1

print("This is starting point of program 1...")

try:
    print(x)
except:
    print("Exception occured")

print("This is the end of the program 1...")

# Ex 2

print("This is starting point of program 2...")

try:
    print(10 / 0)
except:
    print("Exception occured")

print("This is the end of the program 2...")

# Ex 3

try:
    num1, num2 = 10, 5
    result = num1 / num2
    print(result)
except ZeroDivisionError:
    print("Throw ZeroDivisionError exception")
except SyntaxError:
    print("Throw SyntaxError exception")
except:
    print("Exception handled")
else:
    print("Else: No exceptions occurred")
finally:
    print("Finally block always execute....")
