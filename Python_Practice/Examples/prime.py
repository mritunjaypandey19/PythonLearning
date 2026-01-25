def is_prime(num):
    for x in range(2,num):
        if(num%x==0):
            return False
    return True

num= range(2,1000)

prime=list(filter(is_prime,num))
print(len(prime))
print(prime)