name_list = ["Alice", "Bob", "Charlie"]
starts_with_a = [name for name in name_list if name.startswith("C")]
print(starts_with_a)  # Print names that start with 'C'

starts_with_b=[]
for name in name_list:
    if name.startswith("B"):
        starts_with_b=name
        #print(name)
    else:
        pass
print([starts_with_b])