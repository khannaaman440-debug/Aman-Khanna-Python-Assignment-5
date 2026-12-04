# Student: Aman Khanna
# Roll Number: 250000101008
# Subject: Programming for Problem Solving (Python)

# Q38. Convert lowercase letters to uppercase in another file
source = input("Enter source file name: ")
destination = input("Enter destination file name: ")
try:
    with open(source, "r", encoding="utf-8") as file:
        content = file.read()
    with open(destination, "w", encoding="utf-8") as file:
        file.write(content.upper())
    print("Uppercase content saved to", destination)
except FileNotFoundError:
    print("Source file not found.")
