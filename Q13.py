name = input("Enter a file name: ")
lines = []
for i in range(3):
    lines.append(input(f"Enter line {i + 1}: ") + "\n")
with open(name, "w", encoding="utf-8") as f:
    f.writelines(lines)
print("Lines written to", name)