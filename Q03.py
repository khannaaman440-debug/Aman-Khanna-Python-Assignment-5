# Student: Aman Khanna
# Roll Number: 250000101008
# Subject: Programming for Problem Solving (Python)

# Q3. Read first 10 characters from a file
file_name = input("Enter file name: ")
try:
    with open(file_name, "r", encoding="utf-8") as file:
        print(file.read(10))
except FileNotFoundError:
    print("File not found.")
