text = open('demo.txt', 'w+')

# Write user data
def write():
    n = int(input("Enter no of lines: "))
    for i in range(n):
        a = input("Enter input data: ")
        text.write(a + "\n")

# Read + Count
def read_data():
    text.seek(0)  # go to start of file           
    data = text.read()

    print("\n------ File Data ------")
    print(data)

    # Count lines 
    lines = data.strip().split("\n")
    print("\nTotal Lines:", len(lines))

    # Count words
    words = data.split()
    print("Words:", words)
    print("Total Words:", len(words))

    # Characters with spaces
    chars_with_space = len(data)
    print("Characters (with spaces):", chars_with_space)

    # Characters without spaces
    chars_without_space = len(data.replace(" ", "").replace("\n", ""))
    print("Characters (without spaces):", chars_without_space)


# main 
write()
read_data()















# # write to File
# filename = "data.txt"

# n = int(input("Enter number of lines: "))
# with open(filename, "w") as f:
#     for i in range(1, n+1):
#         line = input(f"Enter line {i}: ")
#         f.write(line + "\n")

# print(f"\nData written to {filename}")

# # read from File
# with open(filename, "r") as f:
#     lines = f.readlines()

# print("\nData read from file:")
# for line in lines:
#     print(line, end="")  # lines already have \n

# # count Lines, Words, Characters
# line_count = len(lines)
# word_count = sum(len(line.split()) for line in lines)
# char_with_space = sum(len(line) for line in lines)
# char_without_space = sum(len(line.replace(" ", "").replace("\n","")) for line in lines)


# print("Number of lines:", line_count)
# print("Number of words:", word_count)
# print("Number of characters (with spaces):", char_with_space)
# print("Number of characters (without spaces):", char_without_space)









