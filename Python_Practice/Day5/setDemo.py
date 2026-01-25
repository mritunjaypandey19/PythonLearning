# set {} - A set is a collection which is unordered and unindexed.
# set is mutable

myset = {1, 2, 3, 4, 5, 6, 7}
print(myset)

myset1 = {1, 2, 3, 'apple', 'cat'}
print(myset1)
print(2 in myset1)
print('orange' in myset1)

# add() - to add one value
myset1.add("orange")
print(myset1)

print(len(myset1))

# update() - to add multiple values in set
myset1.update(['mango', 'melon'])
print(myset1)

print(len(myset1))

myset1.remove('orange')
print(myset1)

# keyerror when removing a value which is not present in the set

myset1.discard('apple')
print(myset1)

# myset1.clear()
print(myset1)

# del myset
print(myset)

# union()

myset2 = myset1.union(myset)
print(myset2)

myset1.update(myset2)
print(myset1)



*a,b,c=(1,2,3,4,5,6)

print(a,b,c)