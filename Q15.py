# Student: Aman Khanna
# Roll Number: 250000101008
# Subject: Programming for Problem Solving (Python)

# Q15. Append additional text to an existing file
file_name = input("Enter file name: ")
extra_text = input("Enter text to append: ")
with open(file_name, "a", encoding="utf-8") as file:
    file.write(extra_text + "\\n")
print("Text appended successfully.")
