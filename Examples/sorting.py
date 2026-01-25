a = '1,2,5,3,4'
print(type(a))
b = a.split(',')
c = sorted(b)
print(c)
b.sort()
print(b)
print(type(b))