import array as arr

myarray = arr.array('i', [])
n = int(input("Enter number of elements : "))
print("Enter the elements : ")
for i in range(n):
    x = int(input())
    myarray.append(x)

for i in range(n):
    for j in range(0, n-i-1):
        if myarray[j] > myarray[j+1]:
            myarray[j], myarray[j+1] = myarray[j+1], myarray[j]
print(f'Sorted array is : {myarray}')
for i in range(n):
    print(myarray[i])
  
print("Array in reverse order is : ")
for i in range(n-1, -1, -1):
    print(myarray[i])   