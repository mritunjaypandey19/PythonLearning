person = {'Charlie':29,'Bob':35,'Hellen':22}

listP=[f'{k}:{v}' for k,v in person.items()]

print(listP)

max_key = max(person,key=lambda k: person[k])
print(max_key)

list1 = ["apple", "banana", "cherry"]
lenList=[len(item) for item in list1]
print(lenList)

#List comprehension
squares = [x**2 for x in range(1,5)]
print(squares)
#Dictionary comprehension
squares = {x: x**2 for x in range(1,5)}
print(squares)

#Flatten nested list
nested = [[1, 2], [3, 4],[5,6,'a']]
test=nested[0]+nested[1]
print(test)
flat = [i for sub in nested for i in sub]
print(flat)

#Merge two dictionaries (Python 3.9+)
a = {'x': 1} 
b = {'y': 2}
merged = a | b  # {'x':1, 'y':2}
print(merged)

class Demo:
    def instance(self): return "instance"
    @classmethod
    def class_method(cls): return "class"
    @staticmethod
    def static(): return "static"
    
d1=Demo()
print(d1.instance)
print(d1.class_method)
print(d1.static)

lst = [1,2,2,3]
unique = list(set(lst))
print(unique)

def find_max(lst):
    max_val = lst[0]
    for i in lst:
        if i > max_val:
            max_val = i
    return max_val
print(find_max([4,1,5,8,3,9]))

lst=[3,3,1,45,1,13,2]
mx=lst[0]
res=[]
for i in lst:
    if i > mx:
        mx=i
    res.append(i)
print(mx)
res.sort()
print(res[-1])

#Count occurrences of each character

def char_count(s):
    freq = {}
    for c in s:
        freq[c] = freq.get(c, 0) + 1
    return freq

print(char_count("qa testing"))

def char_count_replace_spaces(s):
    freq = {}
    for c in s.replace(" ", ""):
        freq[c] = freq.get(c, 0) + 1
    return freq

print(char_count_replace_spaces("qa testing"))

#Check if two strings are anagrams

def is_anagram(a, b):
    return sorted(a) == sorted(b)

print(is_anagram("listen", "silent"))   # True

print(sorted("listen")==sorted("silent"))


numbers = [12, 5, 99, 3, 18]

# Bubble Sort (ascending)
for i in range(len(numbers)):
    for j in range(0, len(numbers) - i - 1):
        if numbers[j] > numbers[j + 1]:
            # Swap the elements
            numbers[j], numbers[j + 1] = numbers[j + 1], numbers[j]

print("Sorted list:", numbers)


print(range(10))