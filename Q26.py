# Student: Aman Khanna
# Roll Number: 250000101008
# Subject: Programming for Problem Solving (Python)

# Q26. Demonstrate opening a file in append and read mode (a+)
with open("aplus_demo.txt", "a+", encoding="utf-8") as file:
    file.write("Added using a+ mode.\\n")
    file.seek(0)
    print(file.read())
