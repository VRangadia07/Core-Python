# function word-wise reverse
def reverse_words(s):
    words = s.split()
    reversed_words = [word[::-1] for word in words]  
    return " ".join(reversed_words)

# function for two-character interchange
def swap_two_chars(s):
    words = s.split()
    swapped_words = []
    for word in words:
        new_word = ""
        for i in range(0, len(word), 2):
            pair = word[i:i+2]
            new_word += pair[::-1]
        swapped_words.append(new_word)
    return " ".join(swapped_words)

text = input("Enter the string: ")

# 1) Word-wise reverse
reversed_text = reverse_words(text)
print("Word-wise reversed:", reversed_text)

# 2) Two-character interchange
swapped_text = swap_two_chars(text)
print("After two-character interchange:", swapped_text)
