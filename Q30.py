# Student: Aman Khanna
# Roll Number: 250000101008
# Subject: Programming for Problem Solving (Python)

# Q30. Demonstrate close() and check whether file is closed
file = open("close_demo.txt", "w", encoding="utf-8")
file.write("Demonstrating close method.")
print("Before closing:", file.closed)
file.close()
print("After closing:", file.closed)
