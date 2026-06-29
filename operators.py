#Arithmetic operators
a=5
b=3
print(a+b)
print(a-b)
print(a*b)
print(a%b)
print(a/b)
print(a**b)
print(a//b)


#Relational operators
a=5
b=3
print(a==b)
print(a!=b)
print(a>b)
print(a<b)
print(a>=b)
print(a<=b)


#Assignment operators
x=10
x+=5
print(x)
x-=4
print("-:",x)
x*=2
print("*:",x)
x/=3
print("/:",x)


#Logical operators
age=5
print(age>18 and age<30)
print(age>18 or age<30)
print(not(age>18))


#Membership operators
fruits=["Apple","Banana","Mango"]
print("Apple" in fruits)
print("Mango" not in fruits)


#Identity operators
a=[1,2,3]
b=a
c=[1,2,3]
print(a is b)
print(a is c)
print(a is not c)


#Bitwise opetators
a=5
b=3
print(a&b)#AND
print(a|b)#OR
print(a^b)#XOR
print(~a)#NOT
print(a<<1)#Left shift
print(a>>1)#Right shift