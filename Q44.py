# Student: Aman Khanna
# Roll Number: 250000101008
# Subject: Programming for Problem Solving (Python)

# Q44. Delete an existing file using os module
import os

file_name = input("Enter file name to delete: ")
if os.path.isfile(file_name):
    os.remove(file_name)
    print("File deleted successfully.")
else:
    print("File does not exist.")
