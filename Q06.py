# Student: Aman Khanna
# Roll Number: 250000101008
# Subject: Programming for Problem Solving (Python)

# Q6. Count total number of characters in a text file
file_name = input("Enter file name: ")
try:
    with open(file_name, "r", encoding="utf-8") as file:
        content = file.read()
    print("Total characters =", len(content))
except FileNotFoundError:
    print("File not found.")
