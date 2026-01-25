
#Check prime number

def is_prime(n):
    if n<2: 
        return print(f'{n} Should be greater than 2 and prime check is: {False}')
    for i in range(2,int(n**0.5)+1):
        if n%i==0: return print(f'For {n} prime check is: {False}')
    return print(f'For {n} prime che ck is: {True}')

print(is_prime(3))

#Factorial using recursion

def fact(n):
    if n==0: return 1
    return n * fact(n-1)

print(fact(3))

#Merge two sorted lists

a = [1,3]; b=[2,4]
merged = sorted(a+b)
print(merged)

#Count occurrences
from collections import Counter
print(Counter(['q','w','e','q','r','e']))  # {1:1,2:2,3:1}

#Find duplicates in a list

lst = [1,2,2,3,3,4,1]
duplicates = set([x for x in lst if lst.count(x) > 1])
print(duplicates)

#Fibonacci sequence (iterative)

def fib(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a+b
    return a

print(fib(3))