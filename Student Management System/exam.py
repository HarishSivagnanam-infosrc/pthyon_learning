choice = "yes"
while choice == "yes":

    print("Student Management System")

    student_name = input("Enter Student Name: ")

    python_marks = int(input("Enter Python Marks: "))
    sql_marks = int(input("Enter SQL Marks: "))
    maths_marks = int(input("Enter Maths Marks: "))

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
        result = "PASS"
    else:
        result = "FAIL"

    print("\nStudent Report")
    print("Student Name:", student_name)
    print("Total Marks:", total_marks)
    print("Average:", round(average, 2))
    print("Grade:", grade)
    print("Result:", result)

    choice = input("Do you want to add another student? (yes/no): ")

