# Student: Aman Khanna
# Roll Number: 250000101008
# Subject: Programming for Problem Solving (Python)

# Q20. Store first 100 natural numbers in a text file
with open("natural_numbers.txt", "w", encoding="utf-8") as file:
    for number in range(1, 101):
        file.write(str(number) + "\\n")
print("First 100 natural numbers saved.")
