import random

mynum = random.randint(0, 9)

print("I have a number in my mind (0 - 9). can you guess it?")

while True:
    usernum = int(input("Enter your guess: "))

    if (mynum == usernum):
        print("You are right")
        break
    elif (mynum > usernum):
        print("My number is greater than the number you entered. Try again", end="\n")
    else:
        print("My number is smaller than the number you entered. Try again", end="\n")
