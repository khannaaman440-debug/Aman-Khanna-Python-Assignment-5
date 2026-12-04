# Student: Aman Khanna
# Roll Number: 250000101008
# Subject: Programming for Problem Solving (Python)

# Q46. Display all filenames in a specified directory
import os

directory_name = input("Enter directory path: ")
if os.path.isdir(directory_name):
    for name in os.listdir(directory_name):
        print(name)
else:
    print("Directory does not exist.")
