# Q2. Classify a student's grade based on marks
marks = float(input("Enter marks (out of 100): "))

if marks >= 90:
    grade = "A+"
elif marks >= 80:
    grade = "A"
elif marks >= 70:
    grade = "B"
elif marks >= 60:
    grade = "C"
elif marks >= 50:
    grade = "D"
else:
    grade = "F"

print("Marks:", marks)
print("Grade:", grade)
