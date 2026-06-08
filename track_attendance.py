from add_student import *

def track_attendance():

    roll_no = input("Enter Roll Number : ")
    attendance = int(input("Enter Attendance Percentage : "))

    for i in students:

        if i["roll_no"] == roll_no:

            i["attendance"] = attendance

            if attendance >= 75:
                status = "Good Attendance"
                exam = "Eligible"
            else:
                status = "Low Attendance"
                exam = "Not Eligible"

            print("\n==========================================")
            print("         ATTENDANCE REPORT")
            print("==========================================")
            print("Roll Number :", i["roll_no"])
            print("Name        :", i["name"])
            print("Attendance  :", attendance, "%")
            print("Status      :", status)
            print("Exam Status :", exam)
            print("==========================================")

