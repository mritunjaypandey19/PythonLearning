# Conditional Statement

# Example

age = 15
if age >= 18:
    print('Eligible and age is', age)
else:
    print("Not eligible")

if True:
    print("True")
else:
    print("Not true")

num = 10
if num % 2 == 0:
    print('Even')
else:
    print('Odd')

num = 21
print("Even") if num % 2 == 0 else print("Odd")

a = 1
var = {print("hello"), print("python")} if a >= 10 else {print("hi"), print("java")}

weekno = 5

if weekno == 1:
    print("Sunday")
elif weekno == 2:
    print("Monday")
elif weekno == 3:
    print("Tueday")
elif weekno == 4:
    print("Wednesday")
elif weekno == 5:
    print("Thrusday")
elif weekno == 6:
    print("Friday")
elif weekno == 7:
    print("Saturday")
else:
    print("Invalid weekno")
