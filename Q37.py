# Student: Aman Khanna
# Roll Number: 250000101008
# Subject: Programming for Problem Solving (Python)

# Q37. Display lines that start with a particular character
file_name = input("Enter file name: ")
character = input("Enter starting character: ")
try:
    if len(character) != 1:
        print("Enter exactly one character.")
    else:
        with open(file_name, "r", encoding="utf-8") as file:
            for line in file:
                if line.startswith(character):
                    print(line, end="")
except FileNotFoundError:
    print("File not found.")
