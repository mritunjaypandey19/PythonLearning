nums = [1, 2, 3, 4, 5, 5, 6, 7, 8, 8, 9]
def find_and_remove_duplicates(input_list):
    seen = set()
    duplicates = set()
    result = []
    
    for num in input_list:
        if num in seen:
            duplicates.add(num)
        else:
            seen.add(num)
            result.append(num)
    
    return result, list(duplicates), len(duplicates)


print(find_and_remove_duplicates(nums))

print(find_and_remove_duplicates('cbacdcbc'))