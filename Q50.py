# Student: Aman Khanna
# Roll Number: 250000101008
# Subject: Programming for Problem Solving (Python)

# Q50. Create, write, read, close and finally delete a text file
import os

file_name = "temporary_assignment_file.txt"
file = open(file_name, "w", encoding="utf-8")
file.write("Name: Aman Khanna\\n")
file.write("Roll Number: 250000101008\\n")
file.write("Python file handling demonstration.")
file.close()
print("File closed:", file.closed)

file = open(file_name, "r", encoding="utf-8")
print("File contents:")
print(file.read())
file.close()
print("File closed:", file.closed)

os.remove(file_name)
print("File deleted successfully.")
