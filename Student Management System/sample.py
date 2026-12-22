choice = "yes"
while choice == "yes":
    print("Student Management System")

student_name = input("Enter Student Name: ")

python_marks = int(input("Enter Student Name: "))
sql_marks = int(input("Enter Sql marks: "))
maths_marks = int(input("Enter maths marks: "))

total_marks = python_marks + sql_marks + maths_marks
average = total_marks / 3

if average >= 80:
    grade = "A"
elif average >= 60:
    grade = "B"
elif average >= 35:
    grade = "C"
else:
    grade = "F"

if python_marks >= 35 and sql_marks >= 35 and maths_marks >= 35:
    results = "Pass"
else:
    results = "Fail"

print("\nStudent Report")
print("Student Name:",student_name)
print("Total Marks:",total_marks)
print("Average Marks:",average_marks)
print("Grade:",grade)
print("Result:",result)

choice = input("Do you want to add another student? (yes/no): ")

