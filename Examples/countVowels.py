word = input("Enter word: ")

word = word.casefold()

vowels = "aeiou"

vowelsdata = {}.fromkeys(vowels, 0)
totalvowelcnt = 0

for char in word:
    if char in vowels:
        vowelsdata[char] += 1
        totalvowelcnt += 1

print("Total vowels: ", totalvowelcnt)
for vowel in vowelsdata:
    print(vowel, " -> ", vowelsdata[vowel])
