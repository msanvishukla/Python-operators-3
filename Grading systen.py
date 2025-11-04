math = int(input("Enter your marks in math   "))
english = int(input("Enter your marks in english   "))
science = int(input("Enter your marks in science   "))
french = int(input("Enter your marks in french   "))
history = int(input("Enter your marks in history   "))
total = math + english + science +french + history 
avg = total/5
print("The average is ", avg)
if avg >= 91  and avg <= 100:
    print("Your grade is A")
elif avg >= 81  and avg <= 91:
    print("Your grade is B")
elif avg >= 71  and avg <= 81:
    print("Your grade is C")    
elif avg >= 61  and avg <= 71:
    print("Your grade is D")
elif avg >= 51  and avg <= 61:
    print("Your grade is E")
else :
    print("Try harder !")    