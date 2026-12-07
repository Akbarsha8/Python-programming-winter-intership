
# Student Marks Calculator

# Get marks from the user
mark1 = float(input("Enter Subject 1 marks: "))
mark2 = float(input("Enter Subject 2 marks: "))
mark3 = float(input("Enter Subject 3 marks: "))
mark4 = float(input("Enter Subject 4 marks: "))
mark5 = float(input("Enter Subject 5 marks: "))

# Calculate total
total = mark1 + mark2 + mark3 + mark4 + mark5

# Calculate percentage
percentage = (total / 500) * 100

# Display total and percentage
print("\nTotal Marks:", total, "/ 500")
print("Percentage:", percentage, "%")

# Calculate grade
if percentage >= 90:
    print("Grade: A")

elif percentage >= 80:
    print("Grade: B")

elif percentage >= 70:
    print("Grade: C")

elif percentage >= 60:
    print("Grade: D")

else:
    print("Grade: Fail")
