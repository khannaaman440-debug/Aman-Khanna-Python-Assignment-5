# Student: Aman Khanna
# Roll Number: 250000101008
# Subject: Programming for Problem Solving (Python)

# Q23. Demonstrate opening a file in append mode (a)
with open("append_demo.txt", "a", encoding="utf-8") as file:
    file.write("New line added in append mode.\\n")
print("Data appended to append_demo.txt")
