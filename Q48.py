# Student: Aman Khanna
# Roll Number: 250000101008
# Subject: Programming for Problem Solving (Python)

# Q48. Demonstrate os.path.exists() and os.path.getsize()
import os

path = input("Enter file or directory path: ")
if os.path.exists(path):
    print("Path exists.")
    if os.path.isfile(path):
        print("Size in bytes =", os.path.getsize(path))
    else:
        print("The path is a directory.")
else:
    print("Path does not exist.")
