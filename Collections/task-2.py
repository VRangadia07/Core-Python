student = {}

n = int(input("Enter number of students: "))

for i in range(n):
    
    roll_no = input("Enter roll number: ")
    name = input("Enter name: ")
    marks = float(input("Enter marks: "))

    student[roll_no] = {"name": name, "marks": marks}

print("\nStudent Dict:")
print(student)














student = {}

n = int(input("Enter number of students: "))

for i in range(n):
    while True:
        roll_no = input("Enter roll number: ")
        
        if roll_no in student.keys():
            print("Roll number already exists! Enter a unique roll number.")
        else:
            break

    name = input("Enter name: ")
    marks = float(input("Enter marks: "))

    student[roll_no] = {"name": name, "marks": marks}

print("\nStudent Dictionary:")
print(student)


