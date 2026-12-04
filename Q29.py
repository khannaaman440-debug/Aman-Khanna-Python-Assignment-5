# Student: Aman Khanna
# Roll Number: 250000101008
# Subject: Programming for Problem Solving (Python)

# Q29. Read a file from a specified file pointer position
with open("position_demo.txt", "w", encoding="utf-8") as file:
    file.write("Python Programming")
position = int(input("Enter starting position: "))
with open("position_demo.txt", "r", encoding="utf-8") as file:
    file.seek(position)
    print("Remaining content:", file.read())
