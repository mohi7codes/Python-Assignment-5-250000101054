name = input("Enter a new file name: ")
with open(name, "w", encoding="utf-8") as f:
    f.write("Welcome to Python programming!\n")
print("Welcome message written to", name)