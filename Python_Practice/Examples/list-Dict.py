person = {"name": "Alice", "age": 25, "city": "New York"}

list_of_person = [f"{k}: {v}" for k,v in person.items()]
print(f'List of person: {list_of_person}')


dict1={'apple':3,'orange':5}
dict2={'apple':5,'orange':3}

merge={k: dict1.get(k,0) + dict2.get(k,0) for k in set(dict1) | set(dict2)}
print(merge)

#op={'apple':8,'orange':8}


from collections import Counter

op = dict(Counter(dict1) + Counter(dict2))
print(op)

op = {k: dict1[k] + dict2[k] for k in dict1}
print(op)   # {'apple': 8, 'orange': 8}

