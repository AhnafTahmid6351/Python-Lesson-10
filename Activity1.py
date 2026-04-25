string = input("Enter a word: ")
letter = input("Enter a character:")
counter = 0
i = 0
while i < len(string):
    if (string[i] == letter):
        counter = counter + 1
    i = i + 1
print("The total number of times", letter, "has been printed is", counter)