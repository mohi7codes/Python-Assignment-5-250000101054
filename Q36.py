name = input("Enter the file name: ")
f = open(name, "r", encoding="utf-8")
words = f.read().split()
f.close()
if words:
    print("Longest word:", max(words, key=len))
else:
    print("The file has no words.")