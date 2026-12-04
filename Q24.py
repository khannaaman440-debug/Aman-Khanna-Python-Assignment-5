# Student: Aman Khanna
# Roll Number: 250000101008
# Subject: Programming for Problem Solving (Python)

# Q24. Demonstrate opening a file in read and write mode (r+)
with open("rplus_demo.txt", "w", encoding="utf-8") as file:
    file.write("Hello Python")
with open("rplus_demo.txt", "r+", encoding="utf-8") as file:
    print("Original content:", file.read())
    file.seek(0)
    file.write("Hi")
    file.seek(0)
    print("Updated content:", file.read())
