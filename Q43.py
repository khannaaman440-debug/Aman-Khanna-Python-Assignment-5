# Student: Aman Khanna
# Roll Number: 250000101008
# Subject: Programming for Problem Solving (Python)

# Q43. Rename an existing file using os module
import os

old_name = input("Enter current file name: ")
new_name = input("Enter new file name: ")
if os.path.isfile(old_name):
    os.rename(old_name, new_name)
    print("File renamed successfully.")
else:
    print("File does not exist.")
