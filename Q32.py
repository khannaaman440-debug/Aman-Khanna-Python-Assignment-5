# Student: Aman Khanna
# Roll Number: 250000101008
# Subject: Programming for Problem Solving (Python)

# Q32. Count uppercase and lowercase letters in a file
file_name = input("Enter file name: ")
try:
    with open(file_name, "r", encoding="utf-8") as file:
        content = file.read()
    upper = sum(1 for char in content if char.isupper())
    lower = sum(1 for char in content if char.islower())
    print("Uppercase letters =", upper)
    print("Lowercase letters =", lower)
except FileNotFoundError:
    print("File not found.")
