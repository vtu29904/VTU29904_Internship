#VARIABLE
'''#Variable storing
Name=input("Enter the name:")
Age=int(input("Enter the age:"))
City=input("Enter the city:")

#swap two numbers using temporary
a=10
b=5
temp=a
a=b
b=temp
print("a=",a)
print("b=",b)'''

'''#sum of two variable
a=int(input("Enter the value1:"))
b=int(input("Enter the value2:"))
print(a+b)

#swap without temporary variable
a=10
b=20
a,b = b,a
print("a=",a)
print("b=",b)

#Area of rectangle
length=10
width=5
area=length*width
print("Area=",area)'''


#DATA TYPES

#data type of given variable
'''name="Bhanu"
age=20
a=9.5
is_student=True
fruits=["Apple","Banana","Mango"]
colors=("Apple","Banana","Mango")
numbers={1,2,3}
print(type(name))
print(type(age))
print(type(a))
print(type(is_student))
print(type(fruits))
print(type(colors))
print(type(numbers))

#convert an integer into a float
num=14
result=float(num)
print(result)
print(type(result))

#convert a string into an integer
age="20"
result=int(age)
print(result)
print(type(result))


#create variables of differn data type
a=14
b=14.5
c="Bhanu"
d=["apple","banana","cherry"]
e=(1,2,4)
f={"name":"Bhanu"}

print(type(a))
print(type(b))
print(type(c))
print(type(d))
print(type(e))
print(type(f))


#find the type of user input
a=int(input("Enter the number:"))
print(type(a))'''


#OPERATPOS
'''#sum,difference,product,quotient
a=20
b=10
print("sum=",a+b)
print("difference=",a-b)
print("product=",a*b)
print("quotient=",a/b)

#check Even or Odd
age=14
if age>=18:
    print("Even")
else:
    print("odd")    


#find remainder
a=20
b=40
print("Remainder=",a%b)'''    


thislist=["apple","banana","cherry"]
del thislist()
print(thislist)