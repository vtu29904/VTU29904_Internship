''' greet():
    print("Hello!")
greet()

#Built-in functions
print("Hello")

#len()
name="Hello"
print(len(name))

#type()
x=14
print(type(x))


#user-defined function
def say_hello():
    print("Hello kids")
say_hello()'''


'''#Function without parameters and without Return value
def greet():
    print("Good Morning")
greet()

#Function with parameters and without Return value
def greet(name):
    print("Hello",name)
greet("bhanu")    

#Function without parameters and with Return value
def get_number():
    return 100
num=get_number()
print(num)

#Function with parameters and Return value
def add(a,b):
    return a+b
result=add(10,20)
print(result)'''


#Lambda Function
sequare=lambda x:x*x
print(sequare(5))

#Recursive Function
def countdown(n):
    if n==0:
        print("Done")
    else:
        print(n)
        countdown(n-1)
countdown(3)                    

#Generator Function
def number():
    yield 1
    yield 2
    yield 3
for n in number():
    print(n)    