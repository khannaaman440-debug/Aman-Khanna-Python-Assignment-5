# Student: Aman Khanna
# Roll Number: 250000101008
# Subject: Programming for Problem Solving (Python)

# Q16. Demonstrate difference between write mode and append mode
with open("mode_demo.txt", "w", encoding="utf-8") as file:
    file.write("This text is written in write mode.\\n")

with open("mode_demo.txt", "a", encoding="utf-8") as file:
    file.write("This text is added in append mode.\\n")

with open("mode_demo.txt", "r", encoding="utf-8") as file:
    print(file.read())
