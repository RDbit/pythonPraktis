input_hehe = int(input("How many subjects? "))
score = []
subject = []
str(subject)
for i in range(input_hehe):
    hehe = str(input(f"Put the subject {i + 1}? "))
    subject.append(hehe)

for e in range(len(subject)):
    hihi = int(input(f"grade of the {subject[e]}? "))
    score.append(hihi)

    if hihi < 0:
        print("the score you put is low keep it between 0-100 ")
        break
    elif hihi > 100:
        print("the score you put is way above the thresholled keep it between 0-100 ")
        break
huhu = 0
for i in range(len(score)):
    print(f"{subject[huhu]} score is {score[huhu]}")
    huhu += 1

average = sum(score) / len(score)
print(f"the average is {average:.2f}")

#average = sum(score) / len(score)
#print(f"the average is {average:.2f}\n {subject[0]} is {score[0]}")