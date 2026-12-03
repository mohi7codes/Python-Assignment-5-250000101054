name = input("Enter the file name: ")
ch = input("Enter the starting character: ")
f = open(name, "r", encoding="utf-8")
for line in f:
    if line.startswith(ch):
        print(line, end="")
f.close()