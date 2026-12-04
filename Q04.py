# Student: Aman Khanna
# Roll Number: 250000101008
# Subject: Programming for Problem Solving (Python)

# Q4. Read a file line by line using readline()
file_name = input("Enter file name: ")
try:
    with open(file_name, "r", encoding="utf-8") as file:
        while True:
            line = file.readline()
            if not line:
                break
            print(line, end="")
except FileNotFoundError:
    print("File not found.")
