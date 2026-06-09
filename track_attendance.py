from add_student import *

def track_attendance():

    roll_no = input("Enter Roll Number : ")

    attended_days = int(input("Enter Attended Days : "))
    working_days = int(input("Enter Total Working Days : "))

    attendance = (attended_days / working_days) * 100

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
            print("Roll Number   :", i["roll_no"])
            print("Name          :", i["name"])
            print("Attended Days :", attended_days)
            print("Working Days  :", working_days)
            print("Attendance    :", round(attendance,2), "%")
            print("Status        :", status)
            print("Exam Status   :", exam)
            print("==========================================")
