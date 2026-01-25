import array as arr

a = arr.array('b', [1, 2, 3, 4, 5])
print(a)
print(a.typecode)

for x in a:
    print(f'Array contents : {x}')
    
for i in range(len(a)):
    print(f'Array contents {i} : {a[i]}')