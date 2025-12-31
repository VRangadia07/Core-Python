
# Write lines to demo.txt
def write_lines_to_demo(filename):
    num_lines = int(input("Enter number of lines: "))
    with open(filename, "w") as f:
        for i in range(num_lines):
            line = input(f"Enter line {i + 1}: ")
            f.write(line + "\n")
    print("\nData written to demo.txt.")

# Read and return lines
def read_lines(filename):
    with open(filename, "r") as f:
        return f.readlines()

#  Write reversed lines to dummy.txt
def write_reversed_lines(lines, filename):
    reversed_lines = lines[::-1]
    with open(filename, "w") as f:
        f.writelines(reversed_lines)
    print("\nReversed content written to dummy.txt.")

# Replace word in file
def replace_word_in_file(filename, old_word, new_word):
    with open(filename, "r") as f:
        data = f.read()

    updated_data = data.replace(old_word, new_word)

    with open(filename, "w") as f:
        f.write(updated_data)

    print("\nWord replaced successfully in dummy.txt.")
    print("\nUpdated dummy.txt content:")
    print(updated_data)

# main
demo = "demo.txt"
dummy = "dummy.txt"

write_lines_to_demo(demo)

lines = read_lines(demo)
print("\nContent from demo.txt:")
for line in lines:
    print(line.strip())

write_reversed_lines(lines, dummy)

old_word = input("\nEnter the word to replace: ")
new_word = input("Enter the replacement word: ")

replace_word_in_file(dummy, old_word, new_word)


































































# # number of lines and write to demo.txt
# num_lines = int(input("Enter number of lines: "))

# with open("demo.txt", "w") as f:
#     for i in range(num_lines):
#         line = input(f"Enter line {i + 1}: ")
#         f.write(line + "\n")

# print("\nData written to demo.txt.")

# #read from demo.txt
# with open("demo.txt", "r") as f:
#     lines = f.readlines()

# print("\nContent from demo.txt:")
# for line in lines:
#     print(line.strip())

# # reverse the lines and write to dummy.txt
# reversed_lines = lines[::-1]

# with open("dummy.txt", "w") as f:
#     f.writelines(reversed_lines)

# print("\nReversed content written to dummy.txt.")

# # replace a word in dummy.txt
# old_word = input("\nEnter the word to replace: ")
# new_word = input("Enter the replacement word: ")

# # read dummy.txt
# with open("dummy.txt", "r") as f:
#     data = f.read()

# # replace words
# updated_data = data.replace(old_word, new_word)

# # Write updated data back to dummy.txt
# with open("dummy.txt", "w") as f:
#     f.write(updated_data)

# print("\nWord replaced successfully in dummy.txt.")
# print("\nUpdated dummy.txt content:")
# print(updated_data)











