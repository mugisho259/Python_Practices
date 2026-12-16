# Grading System
marks = int(input("Enter Learner's marks: "))
Lname = input("What is the Learner's name?: ")
Lclass = input("Enter the class of the learner: ")
Lstream = input("Enter the Learner's stream: ")

# Condition
if marks >= 80:
    comment = "Grade A"
elif marks >= 70:
    comment = "Grade B"
elif marks >= 65:
    comment = "Grade C"
elif marks >= 60:
    comment = "Grade D"
elif marks >= 50:
    comment = "Grade E"
else:
    comment = "Failed! Please put in more efforts next Semester"

print("Learner's Name:", Lname)
print("Learner's Class:", Lclass)
print("Learner's Stream:", Lstream)
print("Learner's Marks:", marks)
print("Learner", Lname, "got:", comment)

# Message from the Head Teacher
print("Welcome once again at Mbarara Modern Primary School! We are pleased to have you as our learner in", Lclass, "class.")
print("Feel at home!", Lname)
