def student_info( admission_number, name, grade):
    student_details = {
        "admission_number": admission_number,
        "name": name,
        "grade": grade,
    }
    return student_details

print("WELCOME TO MMUST STUDENT HUB!!")
admission_number = input("ENTER YOUR ADMISSION NUMBER: ")
name = input("ENTER YOUR NAME: ")
grade = input("ENTER YOUR GRADE: ")
student_details = student_info(admission_number, name, grade)
print(f"\nStudent details:\nAdmission_number: {student_details["Admission_number"]}\nName: {student_details["name"]}\nGrade: {student_details["grade"]}")
print("Student Details:", student_details)

if admission_number == "":
    print("Invalid admission number.")
elif len(admission_number) == 19:
    print("Admission number is valid.")
else:
    print("Admission number is invalid.")

if name == "":
    print("Invalid name. Please enter a valid name.")
else:
    print("Name is valid.")

if grade not in ["A", "B", "C", "D", "F"]:
    print("Invalid grade. Please enter a valid grade (A, B, C, D, F).")
elif grade == "A":
    print("Excellent! You have achieved the highest grade.")
elif grade == "B":
    print("Good job! You have achieved a good grade.")
elif grade == "C":
    print("You have achieved an average grade.")
elif grade == "D":
    print("You have achieved a below-average grade.")
elif grade == "F":
    print("You have failed.")
