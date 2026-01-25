num_list = [2,3,4,5]
squared_list = list(map(lambda num: num * num, num_list))
print(squared_list)
filtered_list = list(filter(lambda num: num % 2 == 0, num_list))
print(filtered_list)