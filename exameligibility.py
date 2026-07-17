# Program to check exam eligibility

student_name = input("Enter student name: ")
attendance = float(input("Enter attendance percentage: "))

if attendance >= 75:
    print(student_name, "is eligible to sit for the examination.")
else:
    shortage = 75 - attendance
    print(student_name, "is not eligible for the examination.")
    print("Attendance shortage:", shortage, "%")
