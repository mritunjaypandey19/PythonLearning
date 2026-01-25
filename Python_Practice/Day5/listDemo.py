# Example how to create list

mylist1 = [1, 2, 3, 4, 5]
print(mylist1)

mylist2 = ['apple', 'banana', 'cat']
print(mylist2)

mylist = list()  # Empty list

mylist3 = ['apple', 10, 3, 'cake']
print(mylist3)
print(mylist2[2])

print(mylist1[-1])
print(mylist1[-2])

mylist4 = ['apple', 'banana', 'cherry', 'orange', 'kiwi', 'papaya']

# Range
print(mylist4[2:5])

print(mylist4[-5:-1])

# change the value in list
print(mylist4)
mylist4[0] = 'melon'
print(mylist4)

for i in mylist4:
    print(i)

if 'apple' in mylist4:
    print('Present')
else:
    print('Not present')

if 'apple' in mylist3:
    print('Present')
else:
    print('Not present')

print(len(mylist4))

# Ex: Add items in the list append() and insert()
# Append() - Add at the end of the list
# insert() - Add at the index given

mylist = ['apple', 'melon']
mylist.append('orange')
print(mylist)

mylist.insert(1, 'cherry')
print(mylist)

# Ex: Remove item from the list - pop()

mylist.pop(2)
print(mylist)

# del -  is a keyword to  delete the item based on index

del mylist[0]

print(mylist)

# clear() -  It will clear the list

mylist.clear()
print(mylist)

mylist = list(mylist4)
print(mylist)

# copy()

mylist = mylist2.copy()
print(mylist)

list1 = [1, 2, 3, 4, 5]
list2 = ['a', 'b', 'c']

for i in list2:
    list1.append(i)
    print(list1)

# List is a collection which is ordered and changeable
# In Python list are represented by square brackets [].
# List is mutable(changeable)
