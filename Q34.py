# Student: Aman Khanna
# Roll Number: 250000101008
# Subject: Programming for Problem Solving (Python)

# Q34. Count occurrences of a particular word in a text file
file_name = input("Enter file name: ")
word = input("Enter word to count: ")
try:
    with open(file_name, "r", encoding="utf-8") as file:
        words = file.read().casefold().split()
    count = sum(1 for item in words if item.strip(".,!?;:\"'()[]{}") == word.casefold())
    print("Word occurrences =", count)
except FileNotFoundError:
    print("File not found.")
