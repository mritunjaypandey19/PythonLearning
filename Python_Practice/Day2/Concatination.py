# Concatination

print(10 + 10)
print('10' + '10')
print(10.5 + 20)
print('Welcome' + ' to the python world')

print(True + 5)
print(5 + False)
print(True + True)
print(True + False)

print('10' + ' welcome')


freq ={}
sentence = "welcome to the world of python welcome to the world of code"

for char in sentence.replace(' ', ''):
    if char in freq:
        freq[char] += 1
    else:
        freq[char] = 1

print(freq)