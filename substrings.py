word = input("Please type in a word: ")
char = input("Please type in a character: ")

for i in range(len(word)):
    if word[i] == char:
        if len(word[i:i+3]) > 2:
            print(word[i:i+3])