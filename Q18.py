# Student: Aman Khanna
# Roll Number: 250000101008
# Subject: Programming for Problem Solving (Python)

# Q18. Write student details into a file
name = "Aman Khanna"
roll_number = "250000101008"
marks = input("Enter marks: ")
with open("student_details.txt", "w", encoding="utf-8") as file:
    file.write(f"Name: {name}\\n")
    file.write(f"Roll Number: {roll_number}\\n")
    file.write(f"Marks: {marks}\\n")
print("Student details saved.")
