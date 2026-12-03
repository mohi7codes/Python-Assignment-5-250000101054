name = input("Enter a file name: ")
students = []
for i in range(5):
    students.append(input(f"Enter student name {i + 1}: ") + "\n")
with open(name, "w", encoding="utf-8") as f:
    f.writelines(students)
print("Student names saved.")