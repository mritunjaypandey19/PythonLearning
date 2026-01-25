s = "Welcome"
s = 'Welcome'
s = str('Welcome')
s = str("Welcome")
print(s)

# Empty value string
s = ""
s = ''
s = str()

# Mutable and Immutable
# Mutable - Cannot change the variable value
# Immutabe - Can change the variable value
str1 = "Welcome"
print(id(str1))

str1 = str1 + " to python"
print(id(str1))
print(str1)

# String is Immutable as the value of the variable can be changed or updated anytime.

# + and * in string

str = 'Welcome'
print(str + ' Python Programming')
print(str * 2)
print(str * 5)

# Ex: Slicing []

# Starting Index 0
# Ending Index

str = 'Welcome'
print(str[1:3])  # el
print(str[:6])  # Welcom by default starting index is 0
print(str[2:])  # lcome starting is 2 till  last index

print(str[1:-1])  # elcom last one char is removed

print(str[1:-2])  # elco last 2 char is removed
print(str[0:-5])  # We last 5 char is removed

# Ex: ord() and chr()

print(ord('A'))  # Returns Ascii code of the character
print(chr(65))  # Returns the character based on the ascii code

# Ex: min() max() and len()

print(min('abc'))
print(max('abc'))
print(len('abc'))

# Ex: in , not in operators - returns true/false

s = 'welcome'
print('ome' in s)  # True
print('lose' in s)  # False

print('ome' not in s)  # False
print('lose' not in s)  # True

# Ex: String comparison

print('tim' == 'tie')  # False
print('free' != 'freedom')  # True
print('arrow' > 'aron')  # True
print('right' >= 'left')  # True
print('teeth' < 'tee')  # False
print('yellow' <= 'fellow')  # False
print('abc' > '')  # True

# Ex: Testing string

s = 'welcome to python'

print(s.isalnum())
print('welcome'.isalpha())
print('2012'.isdigit())
print('first number'.isidentifier())
print(s.islower())
print("WELCOME".isupper())
print(" ".isspace())

# EX: Searching for substring

s = 'welcome to python'

print(s.endswith('thon'))
print(s.startswith('wel'))
print(s.find('come'))

print(s.find('become'))
print(s.count('t'))

# Ex: Converting string functions

s = 'Strings in Python'

s1 = s.capitalize()
print(s1)

s2 = s.title()
print(s2)

s3 = s.lower()
print(s3)

s4 = s.upper()
print(s4)

s5 = s.swapcase()
print(s5)

s6 = s.replace('in', 'on')
print(s6)

# Ex: Reverse the string

# Method1:
s = 'welcome'
rev_str = ''
for i in s:
    rev_str = i + rev_str
print(rev_str)

rev_str = s[::-1]  # s[0:7:-1(means last char)]
print(rev_str)
