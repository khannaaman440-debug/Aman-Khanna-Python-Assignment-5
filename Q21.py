# Student: Aman Khanna
# Roll Number: 250000101008
# Subject: Programming for Problem Solving (Python)

# Q21. Demonstrate opening a file in read mode (r)
with open("read_demo.txt", "w", encoding="utf-8") as file:
    file.write("This is sample text for read mode.")
with open("read_demo.txt", "r", encoding="utf-8") as file:
    print(file.read())
