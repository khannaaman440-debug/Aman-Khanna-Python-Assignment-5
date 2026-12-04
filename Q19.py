# Student: Aman Khanna
# Roll Number: 250000101008
# Subject: Programming for Problem Solving (Python)

# Q19. Store multiplication table in a text file
number = int(input("Enter a number: "))
with open("table.txt", "w", encoding="utf-8") as file:
    for i in range(1, 11):
        file.write(f"{number} x {i} = {number * i}\\n")
print("Multiplication table saved to table.txt")
