'''#if statement 
age=15
if age>=10:
    print("you can go to school")

#if else statement
age=15
if age>=18:
    print("you can vote")
else:
    print("you cannot vote") '''   

'''#if elif else statement
age=20
if age>=25:
    print("Grade A")
elif age>=30:
    print("Grade B")
else:
    print("Grade C")'''

#Nested if 
age=int(input("Enter the age:"))
if age>=18:
    if age>=28:
       print("you can vote")
else:
    print("you cannot vote")   