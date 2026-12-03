name = input("Enter a file name: ")
with open(name, "w", encoding="utf-8") as f:
    for num in range(1, 101):
        f.write(f"{num}\n")
print("Numbers 1 to 100 saved to", name)