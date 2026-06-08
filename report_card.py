from add_student import *
from grade import *

def report_card():

    roll_no = input("Enter Roll Number : ")

    for i in students:

        if i["roll_no"] == roll_no:

            percentage = i["marks"]

            if percentage >= 40:
                result = "PASS"
            else:
                result = "FAIL"

            if percentage >= 90:
                grade = "A+"
                remarks = "Excellent"
            elif percentage >= 80:
                grade = "A"
                remarks = "Very Good"
            elif percentage >= 70:
                grade = "B+"
                remarks = "Good"
            elif percentage >= 60:
                grade = "B"
                remarks = "Average"
            elif percentage >= 50:
                grade = "C"
                remarks = "Average"
            elif percentage >= 40:
                grade = "D"
                remarks = "Needs Improvement"
            else:
                grade = "F"
                remarks = "Fail"

            print("\n================================================")
            print("                 REPORT CARD")
            print("================================================")
            print("Roll Number :", i["roll_no"])
            print("Name        :", i["name"])
            print("Marks       :", i["marks"])
            print("Grade       :", grade)
            print("Result      :", result)
            print("Remarks     :", remarks)
            print("================================================")


