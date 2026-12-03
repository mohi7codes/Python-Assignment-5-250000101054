name = input("Enter the file name: ")
word = input("Enter the word to find: ")
f = open(name, "r", encoding="utf-8")
for line in f:
    if word in line:
        print(line, end="")
f.close()