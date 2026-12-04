# Student: Aman Khanna
# Roll Number: 250000101008
# Subject: Programming for Problem Solving (Python)

# Q8. Count total number of words in a text file
file_name = input("Enter file name: ")
try:
    with open(file_name, "r", encoding="utf-8") as file:
        word_count = len(file.read().split())
    print("Total words =", word_count)
except FileNotFoundError:
    print("File not found.")
