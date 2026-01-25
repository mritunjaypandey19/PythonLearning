def myFunc(a, b, c):
    print(a, b, c)


myFunc(10, 20, 30)  # Positional argument
myFunc(a=100, b=200, c=300)  # Keyword argument
myFunc(b=20, c=30, a=40)  # Keyword argument


# Positional argument should always appear before keyword argument
def largest(a, b):
    if a > b:
        return a, b
    else:
        return b, a


print(largest(100, 200))
print(largest(20, 10))
