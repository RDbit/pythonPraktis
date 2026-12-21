input_hehe = int(input("How many subjects? "))
score = []
subject = []
str(subject)
for i in range(input_hehe):
    hehe = str(input(f"Name of the subject {i + 1}? "))
    subject.append(hehe)

for e in range(len(subject)):
    while True:
       try: 
        hihi = float(input(f"grade of the {subject[e]}? "))           
        if 0 <= hihi <= 100:
         score.append(hihi)
         print(f"the score of {subject[e]} is recorded ")
         break
        else:
         print("The input score is out of range keep it between 0-100 ")
       except ValueError:
          print("Invalid input! Please enter a number.")
huhu = 0
for i in range(len(score)):
    print(f"{subject[huhu]} score is {score[huhu]}")
    huhu += 1

average = sum(score) / len(score)
print(f"the average is {average:.2f}")
