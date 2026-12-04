# Student: Aman Khanna
# Roll Number: 250000101008
# Subject: Programming for Problem Solving (Python)

# Q12. Write five student names into a text file
names = ["Aman Khanna", "Rahul", "Priya", "Neha", "Rohit"]
with open("students.txt", "w", encoding="utf-8") as file:
    for name in names:
        file.write(name + "\\n")
print("Five student names written to students.txt")
