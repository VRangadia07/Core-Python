n = int(input("Enter number of elements: "))

ls = []
for i in range(n):
    ele = int(input(f"Enter element {i+1}: "))
    ls.append(ele)

print("Main List:", ls)
print("Total Sum:", sum(ls))


if sum(ls) % 2 != 0:
    print("Cannot divide list into two equal-sum sublists (odd total).")
else:
    target = sum(ls) // 2
    s1 = []
    curr_sum = 0

    #first sublist
    for x in ls:
        if curr_sum + x <= target:
            s1.append(x)
            curr_sum += x
        if curr_sum == target:
            break

    # sublist
    s2 = ls.copy()
    for x in s1:
        s2.remove(x)

    print("\nSublist 1:", s1, "=>", sum(s1))
    print("Sublist 2:", s2, "=>", sum(s2))
