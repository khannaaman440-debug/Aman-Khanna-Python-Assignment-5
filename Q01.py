# Student: Aman Khanna
# Roll Number: 250000101008
# Subject: Programming for Problem Solving (Python)

# Q1. Open an existing text file in read mode and display its contents
file_name = input("Enter file name: ")
try:
    with open(file_name, "r", encoding="utf-8") as file:
        print(file.read())
except FileNotFoundError:
    print("File not found.")
