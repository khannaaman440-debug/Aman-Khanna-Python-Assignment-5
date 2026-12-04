# Student: Aman Khanna
# Roll Number: 250000101008
# Subject: Programming for Problem Solving (Python)

# Q2. Read entire contents of a file using read()
file_name = input("Enter file name: ")
try:
    with open(file_name, "r", encoding="utf-8") as file:
        content = file.read()
    print(content)
except FileNotFoundError:
    print("File not found.")
