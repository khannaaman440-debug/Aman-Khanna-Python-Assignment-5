# Student: Aman Khanna
# Roll Number: 250000101008
# Subject: Programming for Problem Solving (Python)

# Q42. Display name and other available information of a file
import os

file_name = input("Enter file name: ")
if os.path.exists(file_name):
    print("Name:", os.path.basename(file_name))
    print("Absolute path:", os.path.abspath(file_name))
    print("Size in bytes:", os.path.getsize(file_name))
    print("Is file:", os.path.isfile(file_name))
    print("Is directory:", os.path.isdir(file_name))
else:
    print("Path does not exist.")
