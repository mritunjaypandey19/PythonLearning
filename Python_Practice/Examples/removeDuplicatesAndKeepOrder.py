def remove_duplicates_keep_order(s):
    result = ""
    seen = set()
    for char in s:
        if char not in seen:
            seen.add(char)
            result += char
    return result

# Example
s = "cbacdcbc"
print(remove_duplicates_keep_order(s))  # Output: cbad

def remove_duplicates_keep_order1(s):
    result = []
    for char in s:
        if char not in result:   # check if the char is already in the result list
            result.append(char)
    return ''.join(result)

# Example
s = "cbacdcbc"
print(remove_duplicates_keep_order1(s))  # Output: cbad

s = "cbacdcbc"
result = ''.join([c for i, c in enumerate(s) if c not in s[:i]])
print(result)  # Output: cbad


inpt='aaaccvvv'
cnt=1
opt=''

for i in range(1,len(inpt)):
    if inpt[i] == inpt[i-1]:
        print(f'i is {inpt[i]}')
        print(f'i-1 is {inpt[i-1]}')
        cnt+=1
        print('after cnt is',cnt)
    else:
        opt+=inpt[i-1]+str(cnt)
        cnt=1
opt+=inpt[-1]+str(cnt)

print(opt)

res=''
for c in s:
    if c not in res:
        res=res+c
        #''.join(res)
print(res)