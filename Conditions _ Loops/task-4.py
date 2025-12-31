rows = int(input("Enter number of rows: "))

for i in range(1, rows + 1):
    
    for j in range(i):
        print(1, end=' ')
    print()

# number wise
rows = int(input("Enter number of rows: "))

num = 1
for i in range(1, rows + 1):
    for j in range(i):
        print(num, end=' ')
        num += 1
    print()
    


#  reverse right-angled triangle pattern
rows = int(input("Enter number of rows: "))

for i in range(rows, 0, -1):
    for j in range(i):
        print('*', end=' ')
    print()


# center-aligned right-angled triangle 
rows = int(input("Enter number of rows: "))

for i in range(1, rows + 1):
    
    for j in range(rows - i):
        print(" ", end="")
    
    
    for k in range(i):
        print("* ", end="")
    
    print()  


# diamond pattern
rows = int(input("Enter number of rows: "))

# Upper triangle
for i in range(1, rows + 1):
    
    for j in range(rows - i):
        print(" ", end="")
    
    
    for k in range(i):
        print("* ", end="")
    
    print()

# Lower triangle
for i in range(rows - 1, 0, -1):
    
    for j in range(rows - i):
        print(" ", end="")
    
    
    for k in range(i):
        print("* ", end="")
    
    print()


