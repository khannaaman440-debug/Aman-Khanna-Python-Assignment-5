# Student: Aman Khanna
# Roll Number: 250000101008
# Subject: Programming for Problem Solving (Python)

# Q25. Demonstrate opening a file in write and read mode (w+)
with open("wplus_demo.txt", "w+", encoding="utf-8") as file:
    file.write("Python w+ mode")
    file.seek(0)
    print(file.read())
