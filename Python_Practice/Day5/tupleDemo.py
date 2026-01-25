# Tuple is immutable (Not changeable)
# Ex: Creating tupple

mytuple = ('apple', 'cherry', 'kiwi')
print(mytuple)

# access tuple items
print(mytuple[1])

# Empty tuple

mytuple1 = ()
print(mytuple1)

# Range of index
mytuple = ('apple', 'cherry', 'kiwi', 'banana')
print(mytuple[1:4])

# Tuple item cannot be changed
# There is a workaround to change the tuple - tuple->list->tuple

mylist = list(mytuple)
print(mylist)
mylist.insert(3,'melon')
mytuple = tuple(mylist)
print(mytuple)

for i in mytuple:
    print(i)
    if 'banana' in i:
        print('Present')
    else:
        print('Not present')
print(mytuple)
print(len(mytuple))
