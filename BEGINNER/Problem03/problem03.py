import random
thenum = random.randint(1, 20)
guess = 0
num_count= 0

while thenum != guess:
    guess = int(input("try guess the number: "))
    if guess > 20:
        print("that's to much bro stay at 1-20")
        continue
    if guess < 1:
        print("that's to low bro should stay at 1-20")
        continue        
    num_count += 1

    if guess < thenum:
        print("ahhh to low")
    
    elif guess > thenum:
        print("ahh to much") 
    

print(f"ahhh you got it\n the num was {thenum}\n you guess it in a loop of {num_count}")
       

