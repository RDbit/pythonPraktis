import random
thenum = random.randint(1, 20)
hehe = 0
count = 0

while thenum != hehe:
    hehe = int(input("Choose 1-20 and try to guess it "))

    if hehe > 20:
        print("thats to high just stay on the 1-20")
        continue
    if hehe < 1:
        print("that's to low just stay on the 1-20")
        continue
    count += 1

    if hehe > thenum:
        print("ahh to far")

    elif hehe < thenum:
        print("ahh sp close")

print(f"yeah you got it the num is {thenum} the count is {count} ")       



