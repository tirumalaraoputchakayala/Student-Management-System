from add_student import *
from grade import *
from report_card import *
from track_attendance import *

while True:

    print("\n===================================")
    print("     SCHOOL MANAGEMENT SYSTEM")
    print("===================================")
    print("1. Add Student Record")
    print("2. Calculate Grade")
    print("3. Generate Report Card")
    print("4. Track Attendance")
    print("5. Exit")
    print("===================================")

    choice = int(input("Enter Your Choice : "))

    if choice == 1:
        add_student()

    elif choice == 2:
        calculate_grade()

    elif choice == 3:
        report_card()

    elif choice == 4:
        track_attendance()

    elif choice == 5:
        print("Thank You")
        break

    else:
        print("Invalid Choice")
