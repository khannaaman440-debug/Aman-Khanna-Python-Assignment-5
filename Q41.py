# Student: Aman Khanna
# Roll Number: 250000101008
# Subject: Programming for Problem Solving (Python)

# Q41. Check whether a specified file exists
import os

file_name = input("Enter file name: ")
if os.path.isfile(file_name):
    print("File exists.")
else:
    print("File does not exist.")
