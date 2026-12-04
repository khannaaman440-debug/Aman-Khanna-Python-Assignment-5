# Student: Aman Khanna
# Roll Number: 250000101008
# Subject: Programming for Problem Solving (Python)

# Q28. Change file pointer position using seek()
with open("seek_demo.txt", "w+", encoding="utf-8") as file:
    file.write("ABCDEFGHIJ")
    file.seek(3)
    print("Content from position 3:", file.read())
