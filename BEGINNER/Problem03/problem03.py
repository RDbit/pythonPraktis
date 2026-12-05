import random

print("This is a python number guessing game try to guess what the computer picked number 1-20")
input = int(input("try guess the number: "))

random = random.randint(1, 20)

if input == random:
    print(f"you get the right num the number was {' 'join(random)} ")
elif input > random:
    print("ahh to much")
elif input < random:
    print("ahhh to low")
else:print("that are way above 20 though")             

