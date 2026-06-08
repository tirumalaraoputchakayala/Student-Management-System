from add_student import *

def calculate_grade():

    print("\nStudent Grades\n")

    print("------------------------------------------------------------")
    print("Roll No\t\tName\t\tMarks\t\tGrade")
    print("------------------------------------------------------------")

    for i in students:
        if i["marks"] >= 90:
            grade = "A+"
        elif i["marks"] >= 80:
            grade = "A"
        elif i["marks"] >= 70:
            grade = "B+"
        elif i["marks"] >= 60:
            grade = "B"
        elif i["marks"] >= 50:
            grade = "C"
        elif i["marks"] >= 40:
            grade = "D"
        else:
            grade = "F"

        print(i["roll_no"], "\t\t", i["name"], "\t\t", i["marks"], "\t\t", grade)

    print("------------------------------------------------------------")


