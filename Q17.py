# Student: Aman Khanna
# Roll Number: 250000101008
# Subject: Programming for Problem Solving (Python)

# Q17. Copy contents of one text file into another
source = input("Enter source file name: ")
destination = input("Enter destination file name: ")
try:
    with open(source, "r", encoding="utf-8") as src:
        content = src.read()
    with open(destination, "w", encoding="utf-8") as dest:
        dest.write(content)
    print("File copied successfully.")
except FileNotFoundError:
    print("Source file not found.")
