num = int(input("Enter number of lists: "))
lists = []  

for i in range(1, num + 1):
    size = int(input(f"\nEnter number of elements for list {i}: "))
    
    lst = []
    print(f"Enter {size} elements for list {i}: ")
    for j in range(size):
        lst.append(int(input()))
    
    lists.append(lst)

print("\nCreated Lists:", lists)



def calculate(*args):
    if len(args) == 1:
        # Only one list
        print("\ncalculate(ls1) → List is:")
        print(args[0])

    elif len(args) == 2:
        # two lists
        print("\ncalculate(ls1, ls2) → Concatenation + Max/Min:")
        final = args[0] + args[1]
        print("Concatenated List:", final)
        print("Maximum Element:", max(final))
        print("Minimum Element:", min(final))

    elif len(args) == 3:
        # three lists
        print("\ncalculate(ls1, ls2, ls3) → Internal Addition:")
        final = args[0] + args[1] + args[2]
        print("Concatenated List:", final)
        print("Sum of all elements:", sum(final))

    else:
        # n lists 
        print("\ncalculate(n lists) → Squares + Odd elements using lambda:")
        
        # one-line concatenation
        final = [x for lst in args for x in lst]
        print("Concatenated Final List:", final)

        # square of each element using lambda
        square_list = list(map(lambda x: x*x, final))
        print("Squares of all elements:", square_list)

        # odd number using lambda + filter
        odd_list = list(filter(lambda x: x % 2 != 0, final))
        print("Odd Numbers:", odd_list)



print("\n---------------------")

# created n lists, for this 
if num == 1:
    calculate(lists[0])
elif num == 2:
    calculate(lists[0], lists[1])
elif num == 3:
    calculate(lists[0], lists[1], lists[2])
else:
    calculate(*lists)  
