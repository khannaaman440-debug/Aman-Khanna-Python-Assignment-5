# Student: Aman Khanna
# Roll Number: 250000101008
# Subject: Programming for Problem Solving (Python)

# Q9. Display lines containing a particular word
file_name = input("Enter file name: ")
word = input("Enter word to search: ")
try:
    with open(file_name, "r", encoding="utf-8") as file:
        for line in file:
            if word.casefold() in line.casefold():
                print(line, end="")
except FileNotFoundError:
    print("File not found.")
