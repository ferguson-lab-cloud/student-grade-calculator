#Student Grade CAlculator
name = input("Enter student name: ")
#Aquire user details
assignments = float(input("Enter assignment score (out of 20): "))
if assignments < 0 or assignments > 20:
    print("Invalid assignment score. Please enter a score between 0 and 20.")
    exit()
midsemester = float(input("Enter midterm score (out of 30): "))
if midsemester < 0 or midsemester > 30:
    print("Invalid midterm score. Please enter a score between 0 and 30.")
    exit()
finalexam = float(input("Enter final exam score (out of 50): "))
if finalexam < 0 or finalexam > 50:
    print("Invalid final exam score. Please enter a score between 0 and 50.")
    exit()
#calculate total
total = assignments + midsemester + finalexam
#determine grade
if total >= 80:
    grade = "A"
elif total >= 70:
    grade = "B"
elif total >= 60:
    grade = "C"
elif total >= 50:
    grade = "D"
else:
    grade = "F"

if grade == "A":
    remark = "Excellent"
elif grade == "B":
    remark = "Very Good"    
elif grade == "C":
    remark = "Good"
elif grade == "D":
    remark = "Pass"
else:
    remark = "Fail"

print("\n-- Student Result --")
print("Name:", name)
print("Total Score:", total)
print("Grade:", grade)
print("Remark: ", remark )