number = int(input("Enter number: "))

if number < 1:
    print("Number needs to be greater than 1")
elif number == 1:
    print(number, " is neither prime nor composite")
else:
    for divisor in range(2, (number // 2) + 1):
        if (number % divisor) == 0:
            print(number, " is a composite number")
            break
    else:
        print(number, "is a prime number")
