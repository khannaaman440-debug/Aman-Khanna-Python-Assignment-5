# Student: Aman Khanna
# Roll Number: 250000101008
# Subject: Programming for Problem Solving (Python)

# Q45. Create a new directory using os module
import os

directory_name = input("Enter directory name: ")
try:
    os.mkdir(directory_name)
    print("Directory created successfully.")
except FileExistsError:
    print("Directory already exists.")
