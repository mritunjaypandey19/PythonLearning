text ='Orangeapplepaaa'

cntV=0

for letter in text:
    if letter in 'aeiouAEIOU':
        cntV+=1

print(cntV)

lst1 = ['a','b','c']
lst2 = [1,2,3]

res=zip(lst1,lst2)
print(dict(res))

num_list = [2,3,4,5,6]

print(list(map(lambda num:num**2,num_list)))

print(list(filter(lambda num:num%2==0,num_list)))


student = {
    "name": "John",
    "age": 21,
    "id": 1001
}

print(list(student.values())[1])
print(list(student.keys())[1])
for key in student.keys():
    if key=='age':
        print(key)

second_KeyValue=[f'{x}:{y}' for x,y in student.items() if x=='age']

print(second_KeyValue)

def greet(greeting, *names):
    for name in names:
        print(f"{greeting}, {name}!")

greet("Hello", "Alice", "Bob", "Charlie")

def display_info(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")

display_info(name="Alice", age=25, city="NY")

def employee_info(department, *args, **kwargs):
    print(f"Department: {department}")
    print(f"Employees: {args}")
    print(f"Details: {kwargs}")

employee_info("HR", "Alice", "Bob", manager="Carol", location="NY")


seasons = ["Spring", "Summer", "Fall", "Winter"]

for i, season in enumerate(seasons):
    print(i, season)