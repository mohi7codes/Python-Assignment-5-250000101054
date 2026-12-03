name = input("Enter a file name: ")
with open(name, "w", encoding="utf-8") as f:
    f.write("This text was written in write mode.\n")
with open(name, "a", encoding="utf-8") as f:
    f.write("This text was added in append mode.\n")
with open(name, "r", encoding="utf-8") as f:
    print(f.read())