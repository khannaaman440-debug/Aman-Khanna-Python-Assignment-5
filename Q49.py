# Student: Aman Khanna
# Roll Number: 250000101008
# Subject: Programming for Problem Solving (Python)

# Q49. Rename a text file and then display its contents
import os

old_name = input("Enter current file name: ")
new_name = input("Enter new file name: ")
if os.path.isfile(old_name):
    os.rename(old_name, new_name)
    print("File renamed successfully.")
    with open(new_name, "r", encoding="utf-8") as file:
        print("File contents:")
        print(file.read())
else:
    print("File does not exist.")
