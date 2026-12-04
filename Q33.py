# Student: Aman Khanna
# Roll Number: 250000101008
# Subject: Programming for Problem Solving (Python)

# Q33. Count digits and special characters in a text file
file_name = input("Enter file name: ")
try:
    with open(file_name, "r", encoding="utf-8") as file:
        content = file.read()
    digits = sum(1 for char in content if char.isdigit())
    special = sum(1 for char in content if not char.isalnum() and not char.isspace())
    print("Digits =", digits)
    print("Special characters =", special)
except FileNotFoundError:
    print("File not found.")
