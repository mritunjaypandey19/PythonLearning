data = {'a': 10, 'b': 20, 'c': 5}
max_key = max(data, key=lambda k: data[k])
print(max_key , 'value is : ' , data[max_key])  # Print the key with the maximum value


sentence = "Python is a powerful programming language"
print(sentence.split())
print(max(sentence.split(), key=len))

word=sentence.split()

long=''
for w in word:
    if len(w)>len(long):
        long=w
print(f'Longest word: "{long}" is having length: {len(long)}')


def decorator(func):
    def wrapper():
        print("Before")
        func()
        print("After")
    return wrapper

@decorator
def hello(): print("Hello")
hello()