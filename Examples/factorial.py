factorial = 1
num = int(input("Enter number: "))

if (num < 0):
    print("Negative number")
elif (num < 2):
    print("{}! = {}".format(num, factorial))
else:
    for num in range(num, 1, -1):
        factorial = factorial * num
        print("{}! = {}".format(num, factorial))
