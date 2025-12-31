ls = [1, 2, 3, "11", ['a', 'b', 'c'], 4, 5, 6,
     ['d', 'e', 'f'], 7, 'g', 8, 'h',
     [9, 10, 'i', 'j'], 11, 'aansh']

def print_item(x):
    if isinstance(x, int):
        print(x)
    
    elif isinstance(x, str) and x.isdigit():
        print(x)

    elif isinstance(x, str):
        print("    " + x)

for item in ls:
    if isinstance(item, list):
        for sub in item:
            print_item(sub)
    else:
        print_item(item)
























# ls = [1, 2, 3, "11", ['a', 'b', 'c'], 4, 5, 6,
#       ['d', 'e', 'f'], 7, 'g', 8, 'h',
#       [9, 10, 'i', 'j'], 11, 'aansh']

# for item in ls:
#     if type(item) == list:
#         for sub_item in item:
#             print("\t" + str(sub_item)) 
#     else:
#         print(item)
#         if item == 'h':
#             break
