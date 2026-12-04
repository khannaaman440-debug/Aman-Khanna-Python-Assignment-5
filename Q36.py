# Student: Aman Khanna
# Roll Number: 250000101008
# Subject: Programming for Problem Solving (Python)

# Q36. Find the longest word in a text file
file_name = input("Enter file name: ")
try:
    with open(file_name, "r", encoding="utf-8") as file:
        words = file.read().split()
    if words:
        longest = max(words, key=len)
        print("Longest word =", longest)
        print("Length =", len(longest))
    else:
        print("File is empty.")
except FileNotFoundError:
    print("File not found.")
