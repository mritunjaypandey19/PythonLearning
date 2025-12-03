inputstr = "This is the longest word I can write on a notepad"
words = inputstr.split()

longest_word = max(words, key=len)
print("The longest word is:", longest_word)

new_word = []
for word in words:
    if len(words) > len(word):
        #print(len(word))
        new_word.append(len(word))
        new_word.sort()
    else:
        pass
        #print(len(words))
print("Final list of words:", new_word)
    
