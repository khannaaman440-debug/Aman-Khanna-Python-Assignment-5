# Student: Aman Khanna
# Roll Number: 250000101008
# Subject: Programming for Problem Solving (Python)

# Q10. Display file contents in reverse order of lines
file_name = input("Enter file name: ")
try:
    with open(file_name, "r", encoding="utf-8") as file:
        lines = file.readlines()
    for line in reversed(lines):
        print(line, end="")
except FileNotFoundError:
    print("File not found.")
