word = input("Please type in a word: ")
char = input("Please type in a character: ")

for w in word:
    if w == char:
        print(word[word.index(w):word.index(w)+3])