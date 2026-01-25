Inputtext = 'aaabbcdae'
print(len(Inputtext))
output = ''
count = 1

for i in range(1, len(Inputtext)):
    if Inputtext[i] == Inputtext[i - 1]:
        count += 1
    else:
        output += Inputtext[i - 1] + str(count)
        count = 1

# Add the last character group
output += Inputtext[-1] + str(count)

print(output)  # Output: a3b2c1d1e1
print(len(output))
