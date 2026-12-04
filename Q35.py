# Student: Aman Khanna
# Roll Number: 250000101008
# Subject: Programming for Problem Solving (Python)

# Q35. Search for a specific word in a file
file_name = input("Enter file name: ")
word = input("Enter word to search: ")
try:
    with open(file_name, "r", encoding="utf-8") as file:
        content = file.read().casefold().split()
    found = any(item.strip(".,!?;:\"'()[]{}") == word.casefold() for item in content)
    print("Word exists in file." if found else "Word does not exist in file.")
except FileNotFoundError:
    print("File not found.")
