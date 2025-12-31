def write_data(n):
    with open("studentInfo.txt", "w") as info, open("studentMarks.txt", "w") as marks:
        for i in range(1, n + 1):
            rollno = input(f"Enter rollno for student {i}: ")
            name = input(f"Enter name for student {i}: ")
            
            # rollno-name
            info.write(f"{rollno}-{name}\n")

            print(f"Enter marks of 3 subjects for {name}:")
            m1 = int(input("Subject 1: "))
            m2 = int(input("Subject 2: "))
            m3 = int(input("Subject 3: "))

            # rollno-marks
            marks.write(f"{rollno}-{m1}-{m2}-{m3}\n")



# cal function
def calculate_grade():
    info_data = {}
    with open("studentInfo.txt", "r") as f:
        for line in f:
            roll, name = line.strip().split("-")
            info_data[roll] = name

    student_avg = []
    with open("studentMarks.txt", "r") as f:
        for line in f:
            roll, m1, m2, m3 = line.strip().split("-")
            avg = (int(m1) + int(m2) + int(m3)) / 3
            student_avg.append((roll, info_data[roll], avg))


    student_avg.sort(key=lambda x: x[2], reverse=True)
    
    
    agradelist = []
    bgradelist = []
    cgradelist = []

    for roll, name, avg in student_avg:
        if 80 <= avg <= 100:
            agradelist.append((roll, name, avg))
        elif 60 <= avg < 80:
            bgradelist.append((roll, name, avg))
        elif 40 <= avg < 60:
            cgradelist.append((roll, name, avg))

    # write only if list is not empty
    if agradelist:
        with open("Agrade.txt", "w") as A:
            for roll, name, avg in agradelist:
                A.write(f"{roll}-{name}-{avg:.2f}\n")

    if bgradelist:
        with open("Bgrade.txt", "w") as B:
            for roll, name, avg in bgradelist:
                B.write(f"{roll}-{name}-{avg:.2f}\n")

    if cgradelist:
        with open("Cgrade.txt", "w") as C:
            for roll, name, avg in cgradelist:
                C.write(f"{roll}-{name}-{avg:.2f}\n")

    print("\nGrade files created ONLY for grades that have students.")
    
    
    

    # with open("Agrade.txt", "w") as A, open("Bgrade.txt", "w") as B, open("Cgrade.txt", "w") as C:
    #     for roll, name, avg in student_avg:
    #         if 80 <= avg <= 100:
    #             A.write(f"{roll}-{name}-{avg:.2f}\n")
    #         elif 60 <= avg < 80:
    #             B.write(f"{roll}-{name}-{avg:.2f}\n")
    #         elif 40 <= avg < 60:
    #             C.write(f"{roll}-{name}-{avg:.2f}\n")

    # print("\nGrade files created successfully.")
