# Student: Aman Khanna
# Roll Number: 250000101008
# Subject: Programming for Problem Solving (Python)

# Q5. Read all lines using readlines()
file_name = input("Enter file name: ")
try:
    with open(file_name, "r", encoding="utf-8") as file:
        lines = file.readlines()
    for line in lines:
        print(line, end="")
except FileNotFoundError:
    print("File not found.")
