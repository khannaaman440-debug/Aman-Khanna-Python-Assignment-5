# Student: Aman Khanna
# Roll Number: 250000101008
# Subject: Programming for Problem Solving (Python)

# Q13. Write multiple lines using writelines()
lines = [
    "Python Programming\\n",
    "File Handling\\n",
    "Reading and Writing Files\\n"
]
with open("topics.txt", "w", encoding="utf-8") as file:
    file.writelines(lines)
print("Lines written to topics.txt")
