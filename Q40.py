# Student: Aman Khanna
# Roll Number: 250000101008
# Subject: Programming for Problem Solving (Python)

# Q40. Merge two text files into a third file
file1 = input("Enter first file name: ")
file2 = input("Enter second file name: ")
output_file = input("Enter output file name: ")
try:
    with open(file1, "r", encoding="utf-8") as first:
        content1 = first.read()
    with open(file2, "r", encoding="utf-8") as second:
        content2 = second.read()
    with open(output_file, "w", encoding="utf-8") as output:
        output.write(content1)
        output.write("\\n")
        output.write(content2)
    print("Files merged into", output_file)
except FileNotFoundError:
    print("One of the input files was not found.")
