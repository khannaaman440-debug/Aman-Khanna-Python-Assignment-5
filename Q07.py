# Student: Aman Khanna
# Roll Number: 250000101008
# Subject: Programming for Problem Solving (Python)

# Q7. Count total number of lines in a text file
file_name = input("Enter file name: ")
try:
    with open(file_name, "r", encoding="utf-8") as file:
        line_count = sum(1 for _ in file)
    print("Total lines =", line_count)
except FileNotFoundError:
    print("File not found.")
