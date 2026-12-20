student_name = "Arun"
print("student_name:",student_name)
python_marks = 85
print("python_marks:",python_marks)
sql_marks = 75
print("sql_marks:",sql_marks)
maths_marks = 90
print("maths_marks:",maths_marks)

total_marks =  python_marks + sql_marks + maths_marks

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
    result = "PASS"
else:
    result = "FAIL"


print("===== Student Report =====")
print("Student Name:", student_name)
print("Total Marks:", total_marks)
print("Grade:", grade)
print("Result:", result)
print("Average: ",average)