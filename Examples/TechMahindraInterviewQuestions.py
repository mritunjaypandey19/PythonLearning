#Remove even numbers and find all odd numbers and reverse it
arr =[1,2,4,5,8,9]
newArr=[]
for a in arr:
    if a%2 != 0:
        print(f"{a} is not even")
        newArr.append(a)
        
    else:
        print(f"{a} is Even")
      
print(f"Reversed Odd numbers {newArr[::-1]}")
        
#Reverse string 
str1="Mritunjay"
print(str1[::-1])

