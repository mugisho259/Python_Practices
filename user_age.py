"""
x=5
print("the value of x is: ",x)
print(type(x))
#Data types
#string
#Int
#float
#boolean
name="Malika"
print("Marie ",name)
num1=3.9
print(type(num1))
isMarried=False
print(type(isMarried))
# Simple program 
a=19
x=9
sum=a+x
print("The total of thetwo numbers is equal to:"+str(sum))
#using global variables
name1="Malika"
def myfunc():
    print("Goodnight dear: "+name1)
myfunc()
"""
#Simple program that asks the user her identity and computes her current age then wishes her nice studies
print("Welcome back Mrs Marie Malika from Mount Kigali University")
print("Hello",)
name=input("What is your name?")
question1=input("What is your favorite course unit in Your program?: ")
print("I am glad to meet you!")
question2=input("How old are you?")
question3=input("Are you sure you are " + question2 + " years old?")
#Compute the user's age
currentYear=int(input("Enter current year:"))
DateofBirth=int(input("Type your date of birth:"))
userAge=currentYear-DateofBirth
print("My favorite course unit is: ",question1)
print("I am ",question2)
print("Feedback:",question3)
print("You are ",userAge," years old.")
print("I wish you nice studies!",name)