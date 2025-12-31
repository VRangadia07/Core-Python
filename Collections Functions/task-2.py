students = {}

n = int(input("Enter number of students: "))

# dynamically create student entries with grade=None
for i in range(1, n + 1):
    students[f's{i}'] = dict(rollno=None, name=None, marks=None, grade=None)


# input data for each student
for key in students:
    rollno = input(f"\nEnter roll number for {key}: ")
    name = input(f"Enter name for {key}: ")
    marks = float(input(f"Enter marks for {key}: "))
    students[key].update(rollno=rollno, name=name, marks=marks)

# calculate grade dynamically
for key, value in students.items():
    marks = value.get('marks', 0)
    if 90 <= marks <= 100:
        grade = 'A'
    elif 80 <= marks < 90:
        grade = 'B'
    elif 60 <= marks < 80:
        grade = 'C'
    elif 40 <= marks < 60:
        grade = 'D'
    else:
        grade = 'Fail'
    students[key].update(grade=grade)


print("\nFinal Student Dictionary:")
print(f"student={{ {', '.join(f'\'{k}\': {v}' for k, v in students.items())} }}")

# updating marks and recalculating grade
update_marks = input("\nEnter Roll Number to update marks: ")

found_key = None

for k, v in students.items():
    if v['rollno'] == update_marks:
        found_key = k
        break

if found_key is None:
    print("\nRoll number not found!")
else:
    new_marks = float(input(f"Enter new marks for roll {update_marks}: "))
    students[found_key].update(
        marks=new_marks,
    )

# grade for the updated 
marks = students[update_marks].get('marks', 0)
if 90 <= marks <= 100:
    grade = 'A'
elif 80 <= marks < 90:
    grade = 'B'
elif 60 <= marks < 80:
    grade = 'C'
elif 40 <= marks < 60:
    grade = 'D'
else:
    grade = 'Fail'
students[update_marks].update(grade=grade)


print("\nUpdated Student Dictionary:")
print(f"student={{ {', '.join(f'\'{k}\': {v}' for k, v in students.items())} }}")



















# n = int(input("Enter number of students: "))

# students = {}  

# for i in range(1, n + 1):
#     key = f's{i}'   
#     rollno = input(f"Enter roll number for student {i}: ")
#     name = input(f"Enter name for student {i}: ")
#     marks = float(input(f"Enter marks for student {i}: "))


#     if 90 <= marks <= 100:
#         grade = "A"
#     elif 80 <= marks < 90:
#         grade = "B"
#     elif 60 <= marks < 80:
#         grade = "C"
#     elif 40 <= marks < 60:
#         grade = "D"
#     else:
#         grade = "Fail"


#     students[key] = {
#         "rollno": rollno,
#         "name": name,
#         "marks": marks,
#         "grade": grade
#     }


# print("\nFinal Student Dictionary:")
# print(students)



