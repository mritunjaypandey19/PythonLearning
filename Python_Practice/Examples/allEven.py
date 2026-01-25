numbers = [2,4,6,8,10,12,14,16]
even_numbers = [num for num in numbers if num % 2 == 0]
all_even = len(even_numbers) == len(numbers)
print("All numbers are even:", all_even)

print(f'Is all numbers in the list even? {all(even_numbers)}')