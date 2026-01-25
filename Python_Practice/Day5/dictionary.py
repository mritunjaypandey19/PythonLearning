# Dictionary {} - A set is a collection which is unordered and indexed.
# Dictionary is mutable(Changeable)
# dictionary uses key and value pair

# Ex: Creation

mydict = {101: 'bat', 102: 'ball', 103: 'wicket'}
print(mydict)

# Ex: Accessing items from dict
mydict1 = {
    "Brand": "Hyundai",
    "Model": "i20",
    "Year": 2025
}

print(mydict1["Brand"])

# Using get()

print(mydict1.get('Model'))

# Change values in the dict

print(mydict1)
mydict1['Year'] = 2024
print(mydict1)

for i in mydict1:
    print(i)  # key
    print(mydict1[i])  # value

for i in mydict1.values():
    print(i)  # value

for x, y in mydict1.items():
    print(x, y)  # key and value

print('Model' in mydict1)

# Add item

mydict1['Color'] = 'Blue'
print(mydict1)

print(len(mydict1))

print(2024 in mydict1.values())

# Remove items

mydict1.pop('Color')
print(mydict1)

del mydict[101]
print(mydict)

mydict.clear()
print(mydict)
# del mydict
print(mydict)

# Copy
mydict3 = mydict1.copy()
mydict = mydict1
print(mydict)
print(mydict3)
