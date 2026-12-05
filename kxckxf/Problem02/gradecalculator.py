math = int(input("Enter math grade: "))
science = int(input("Enter science grade: "))
english = int(input("Enter englisg grade: "))

plus = int(math + science + english )
average = float(plus / 3)
if average >= 95:
    print(f"excelent grade and the average is {average}")
elif average >= 75:
    print(f"passed grade and the average is {average}")
else:
    print(f"failed and the average is {average}")    