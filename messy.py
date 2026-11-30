import random
student = ""
student = student + "id" + "\t"
student = student + "Name" + "\t"
student = student + "Marks" +"\n"

f = open("MessyData.txt","a")
f.write((student))

names = ["Aditya" , "Rahul" , "Aman" , "Rohan" , "Ravi"]
prev_id = 0
blank_count = 0
for i in range(1,101):
    student = ""
    if(i != 1 and random.random() < 0.02):
        student = student + (str)(prev_id) + "\t"
        blank_count +=1
    else:
        student = student + (str)(i) + "\t"
    student = student + random.choice(names) + "\t"
    r = random.random()
    if (r < 0.05):
        student = student + "" + "\t"
        blank_count +=1
    elif(r < 0.08):
        student = student + "AB" + "\t"
        blank_count +=1
    elif(r < 0.1):
        student = student + "N/A" + "\t"
        blank_count +=1
    else:
        student = student + (str)(random.randint(0,100)) + "\t"
    f.write(student+"\n")

    
print(blank_count)

f.close
