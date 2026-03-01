# Using Conditional Statements, write code for Grade of Students

marks = int(input("Enter Your Marks: "))

if (marks >= 90):
    print("A+")
elif (marks >= 80 and marks < 90):
    print("A")
elif (marks >= 70 and marks < 80):
    print("B+")
elif (marks >= 60 and marks < 70):
    print("B")
elif (marks >= 50 and marks < 60):
    print("C")

else:
    print("D")