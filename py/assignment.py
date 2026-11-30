def culculate_total_marks(assignment, cat, exam):
    total= assignment + cat + exam
    return total

assignment  = int(input("ENTER YOUR ASSIGMENT MARKS: ")) 
cat = int(input("ENTER YOUR CAT MARKS: ")) 
exam=int(input("ENTER YOUR EXAM MARKS: "))
marks =culculate_total_marks(assignment, cat, exam)
print ("Total Marks:", marks)

if assignment <=20 :
    pass
else: print ("Invalid marks for assignment. Please enter a value between 0 and 20.")
if cat <= 30 :
    pass
else: print ("Invalid marks for cat. Please enter a value between 0 and 30.")
if exam <= 50 :
    pass
else: print ("Invalid marks for exam. Please enter a value between 0 and 50.")
if marks >= 80:
    print ("Grade: A")
elif marks >= 70:
    print ("Grade: B")
elif marks >= 60:
    print ("Grade: C")
elif marks >= 50:
    print ("Grade: D")
elif marks >= 101:
    print ("wacha jaba bana")    
else:
    print ("Grade: F")

