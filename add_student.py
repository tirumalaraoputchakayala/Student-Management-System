students = []

def add_student():

    roll_no = input("Enter Roll Number : ")
    name = input("Enter Student Name : ")
    marks = int(input("Enter Marks : "))

    student = {
        "roll_no": roll_no,
        "name": name,
        "marks": marks
    }

    students.append(student)

    print("Student Added Successfully")



print("\nStudent Records\n")

print("------------------------------------------------")
print("Roll No\t\tName\t\tMarks")
print("------------------------------------------------")

for i in students:
    print(i["roll_no"], "\t\t", i["name"], "\t\t", i["marks"])

print("------------------------------------------------")
