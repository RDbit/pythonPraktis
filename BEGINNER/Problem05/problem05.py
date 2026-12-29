name = input("Student name? ")
LrN = input("student LRN? ")                           #student info niya
input_hehe = int(input("How many subjects? "))         #kung pila a subject

score = []           # the exam score store here
subject = []         # the str subject of the user input are here
quiz = []          
quiz_ave = []       # store average of the quiz
quizStoreMem = []    # researve array to store quiz score and delete                                                    
final_ave = []
str(subject)


for i in range(input_hehe):         # Loop para makuha ang name sa subject
    hehe = str(input(f"Name of the subject {i + 1}? "))
    subject.append(hehe)

for e in range(input_hehe):         # loop para makuha ang score sa quiz
    quizStoreMem.clear() 
    for a in range(3):
        while True:
           try:
            huhu = float(input(f"Quiz {a + 1} score of {subject[e]}? "))
            if 0 <= huhu <= 40:
               quizStoreMem.append(huhu)
               print(f"the quiz {a + 1} score stored successfully")
               break
            else:
               print(f"the score is invalid all quiz are between 0-40")
           except ValueError:
             print("Invalid input! Please enter a number.")  
             quizAve1 = sum(quizStoreMem) / len(quizStoreMem)
             quizAve2 = quizAve1 / 40
             quizAve3 = quizAve2 * 100
             quiz.append(quizAve3)                      #append to quiz
#             quiz.append(quizStoreMem)
             quizStoreMem.clear()  

for e in range(len(subject)):     #loop para makuha ang exam score
    while True:
       try: 
        hihi = float(input(f"Exam score of the {subject[e]}? "))         
        if 0 <= hihi <= 100:
         score.append(hihi)                                    # append to score
         print(f"the Score of {subject[e]} is recorded ")
         break
        else:
         print("The input score is out of range keep it between 0-100 ")
       except ValueError:
          print("Invalid input! Please enter a number.")

for w in range(0, len(quiz_ave), 3):
   group = quiz_ave[i : i + 3]
   group_sum = sum(group)
   average = group_sum / len(group)
   quiz_ave.append(average)

for i in range(len(subject)):
  for e in range(3):
   final_av = score[i] + quiz[i]
   final_av2 = final_av / 2
   final_ave.append(final_av2)        # append to final_ave

print(score)
print(subject)      # for dubgging if the algo is corect
print(quiz)
print(final_ave)
print(quizStoreMem)
print(final_ave)

#highest_score = max(final_ave)
#highest_index = final_ave.index(highest_score)
#highest_subject = subject[highest_index]
#lowest_score = min(final_ave)
#lowest_index = final_ave.index(lowest_score)
#lowest_subject = subject[lowest_index]
#print(f"==========================\n      Grade Summary    \nName: {name}\nStudent LRN {LrN}\nthe average is {average:.2f}\nthe heighest is {highest_score} in {highest_subject}\nthe lowest is {lowest_score} in {lowest_subject} ")
